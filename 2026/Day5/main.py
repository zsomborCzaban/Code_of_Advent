import sys

#part 1
def applyChange(input, button):
    #print(f"gotten button: {button}, and gotten input: {input}")
    if 'bksp' in button:
        output = int(str(input)[:-1]) if len(str(input)) >= 2 else 0
        return output
    if 'oct' in button:
        output = 0
        number = input
        iterate = 0
        while number > 0:
            output += (number % 8)*(10**iterate)
            number = number // 8
            iterate += 1
        return output
    if '*' in button:
        output = input*int(button[2])
        return output
    if '/' in button:
        output = input//int(button[2])
        return output
    if '->' in button:
        output = int(str(input).replace(button[1], button[4]))
        return output
    if len(button) == 3:
        return input*10+int(button[1])

with open('input.txt', 'r', encoding='utf-8') as file:
    buttons = file.read().split(' ')
    #print(inputs)
    #for input in inputs:
    #    print(len(input))

    achievable_numbers = set()
    for button_layer1 in buttons:
        number_layer1 = 0
        change = applyChange(number_layer1, button_layer1)
        if change == number_layer1:
            continue
        number_layer1 = change
        achievable_numbers.add(number_layer1)

        for button_layer2 in buttons:
            number_layer2 = number_layer1
            change = applyChange(number_layer2, button_layer2)
            if change == number_layer2:
                continue
            number_layer2 = change
            achievable_numbers.add(number_layer2)

            for button_layer3 in buttons:
                number_layer3 = number_layer2
                #print(f'inputing {number_layer3}, with button: {button_layer3}')
                change = applyChange(number_layer3, button_layer3)
                if change == number_layer3:
                    continue
                number_layer3 = change
                #print(f'adding: {number_layer3}')
                achievable_numbers.add(number_layer3)

    sum = 0
    print(achievable_numbers)
    for number in achievable_numbers:
        sum += number
    print(sum)


#part 2
def applyChange_part_2(input, button):
    #print(f"gotten button: {button}, and gotten input: {input}")
    if 'bksp' in button:
        output = int(str(input)[:-1]) if len(str(input)) >= 2 else 0
        if output > 9999:
            return input
        return output
    if 'oct' in button:
        output = 0
        number = input
        iterate = 0
        while number > 0:
            output += (number % 8)*(10**iterate)
            number = number // 8
            iterate += 1
        if output > 9999:
            return input
        return output
    if '*' in button:
        output = input*int(button[2])
        if output > 9999:
            return input
        return output
    if '/' in button:
        output = input//int(button[2])
        if output > 9999:
            return input
        return output
    if '->' in button:
        output = int(str(input).replace(button[1], button[4]))
        if output > 9999:
            return input
        return output
    if len(button) == 3:
        output = input*10+int(button[1])
        if output > 9999:
            return input
        return output

def apply_all_buttons_recursive(number, buttons, achievable_numbers):
    for button in buttons:
        change = applyChange_part_2(number, button)
        if change not in achievable_numbers:
            print(f"number: {number}, change: {change} and we're calling the new recursion")
            achievable_numbers.add(change)
            apply_all_buttons_recursive(change, buttons, achievable_numbers)
    return

with open('input.txt', 'r', encoding='utf-8') as file:
    buttons = file.read().split(' ')
    #print(inputs)
    #for input in inputs:
    #    print(len(input))

    achievable_numbers = set()
    sys.setrecursionlimit(9999) #thats a first :D
    apply_all_buttons_recursive(0, buttons, achievable_numbers)

    sum = 0
    print(achievable_numbers)
    for number in achievable_numbers:
        sum += number
    print(sum)

    not_achievable_numbers = []
    for i in range(10000):
        if i not in achievable_numbers:
            not_achievable_numbers.append(i)
    print(not_achievable_numbers)