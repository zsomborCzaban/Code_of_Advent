from fractions import Fraction
from pathlib import Path


#part 1 - with recursion
def getPointCoords(point, point_to_instructions: dict):
    instruction = point_to_instructions.get(point)
   # print(f'for point: {point}, instruction is: {instruction}')
    if instruction[0] == '=':
        return instruction[1:]
    if instruction[0] == '+':
        base_cord = getPointCoords(instruction[3], point_to_instructions)
        new_coord = [base_cord[0] + instruction[1], base_cord[1] + instruction[2]]
        new_instruction = ['=', new_coord[0], new_coord[1]]
        point_to_instructions[point] = new_instruction
        return new_coord
    if instruction[0] == '/':
        point1 = getPointCoords(instruction[1], point_to_instructions)
        point2 = getPointCoords(instruction[2], point_to_instructions)
        new_coord = [(point1[0] + point2[0])//2, (point1[1] + point2[1]) // 2]
        new_instruction = ['=', new_coord[0], new_coord[1]]
        point_to_instructions[point] = new_instruction
        return new_coord
    raise ValueError(f'incorrect instruction statement in map: {point_to_instructions}')


def parseInstructions_part1(lines):
    point_to_instructions = {}
    for line in lines:
        line = line.split(' ')
        if 'at' in line[1:]:
            point_to_instructions[line[0]] = ['=', int(line[3].split(',')[0]), int(line[3].split(',')[1])]
        if 'from' in line[1:]:
            point_to_instructions[line[0]] = ['+', int(line[2].split(',')[0]), int(line[2].split(',')[1]), line[4]]
        if 'between' in line[1:]:
            point_to_instructions[line[0]] = ['/', line[3], line[5]]
    return point_to_instructions


# Part 2 - exact equations, without recursion.
def parseEquations(lines):
    """Store each instruction as point coefficients and an (x, y) constant."""
    equations = []
    for line in lines:
        words = line.split()
        if not words:
            continue

        if words[2] == 'at':
            # A is at x,y -> A = (x,y)
            terms = [(words[0], 1)]
            coordinates = tuple(Fraction(value) for value in words[3].split(','))
        elif words[2] == 'between':
            # M is between A and B -> 2*M - A - B = (0,0)
            terms = [(words[0], 2), (words[3], -1), (words[5], -1)]
            coordinates = (Fraction(0), Fraction(0))
        elif len(words) == 5 and words[3] == 'from':
            # A is dx,dy from B -> A - B = (dx,dy)
            terms = [(words[0], 1), (words[4], -1)]
            coordinates = tuple(Fraction(value) for value in words[2].split(','))
        else:
            raise ValueError(f'Unknown instruction: {line}')

        coefficients = {}
        for point, coefficient in terms:
            coefficients[point] = coefficients.get(point, Fraction(0)) + coefficient
        coefficients = {point: value for point, value in coefficients.items() if value}
        equations.append((coefficients, coordinates))
    return equations


def buildEquationBasis(equations):
    """Gaussian elimination: give each remaining equation a different leading point."""
    basis = {}
    for coefficients, coordinates in equations:
        coefficients = coefficients.copy()
        coordinates = list(coordinates)
        while coefficients:
            # A consistent point order makes later substitutions non-recursive.
            leading_point = min(coefficients)
            factor = coefficients[leading_point]
            if leading_point not in basis:
                # Normalize, for example 2*A + B = C into A + B/2 = C/2.
                coefficients = {point: value / factor for point, value in coefficients.items()}
                coordinates = [value / factor for value in coordinates]
                basis[leading_point] = (coefficients, coordinates)
                break

            known_coefficients, known_coordinates = basis[leading_point]
            # Subtract a multiple of the existing equation to eliminate this point.
            for point, value in known_coefficients.items():
                coefficients[point] = coefficients.get(point, Fraction(0)) - factor * value
                if coefficients[point] == 0:
                    del coefficients[point]
            coordinates = [coordinates[axis] - factor * known_coordinates[axis] for axis in range(2)]

        if not coefficients and any(coordinates):
            raise ValueError('The location instructions contradict each other')
    return basis


def getPointCoords_part2(point, lines):
    """Return exact coordinates, or None if the instructions do not determine this point."""
    basis = buildEquationBasis(parseEquations(lines))

    # Keep an expression for the requested point: unknown terms plus a constant.
    # Substitute equations until only genuinely free variables remain.
    remaining = {point: Fraction(1)}
    coordinates = [Fraction(0), Fraction(0)]
    for leading_point in sorted(basis):
        factor = remaining.pop(leading_point, Fraction(0))
        if not factor:
            continue
        coefficients, constant = basis[leading_point]
        coordinates = [coordinates[axis] + factor * constant[axis] for axis in range(2)]
        for dependency, value in coefficients.items():
            if dependency == leading_point:
                continue
            remaining[dependency] = remaining.get(dependency, Fraction(0)) - factor * value
            if remaining[dependency] == 0:
                del remaining[dependency]

    if remaining:
        return None
    return [int(value) if value.denominator == 1 else value for value in coordinates]


if __name__ == '__main__':
    input_path = Path(__file__).with_name('input.txt')
    coordinates = getPointCoords_part2('X', input_path.read_text(encoding='utf-8').splitlines())
    if coordinates is None:
        raise ValueError('The location instructions do not determine X')
    print(f'{coordinates[0]},{coordinates[1]}')

