
#part 1
from typing import List


with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()
    #print(len(input[0]))
    #print(len(input))

    square_count = 0
    for j, row in enumerate(input):
        tag_idxs = []
        for i, v in enumerate(row):
            if v == '#':
                tag_idxs.append(i)

        for i, v in enumerate(tag_idxs[:-1]):
            for i_2, v_2 in enumerate(tag_idxs[i+1:]):
                lower_row_idx = j + v_2 - v
                if lower_row_idx < len(input):
                    if input[lower_row_idx][v] == '#' and input[lower_row_idx][v_2] == '#':
                        square_count += 1
                else:
                    break
        
    print(F"part 1 square count: {square_count}")
    #search tags in a line, and save idxs
    #check all tags with eachoter in that line if they have a valid square, inc counter if yes
    #fo on the next row

#part2
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()
    tags = []
    tag_count = 0
    for j in range(len(input)):
        for i in range(len(input[0])-1,-1,-1):
            if input[j][i] == '#':
                tags.append([j,i])

    for n, v in enumerate(tags[:-1]):
        for m, v_2 in enumerate(tags[n+1:]):
            if v_2[1] < v[1]:
                #check to the right side
                vector_v_v2 = [v_2[0] - v[0], v_2[1] - v[1]] #j,i vector
                coord_1_j = v[0] - vector_v_v2[1]
                coord_1_i = v[1] + vector_v_v2[0]
                coord_2_j = v_2[0] - vector_v_v2[1]
                coord_2_i = v_2[1] + vector_v_v2[0]
                if coord_1_j >= 0 and coord_1_j < len(input) and coord_1_i >= 0 and coord_1_i < len(input[0]) and coord_2_j >= 0 and coord_2_j < len(input) and coord_2_i >= 0 and coord_2_i < len(input[0]) and input[coord_1_j][coord_1_i] == '#' and input[coord_2_j][coord_2_i] == '#':
                    tag_count += 1
            else:
                pass
                #check to the left side
    print(f"part 2 sqaure count: {tag_count}")

    
    def wordSquares(self, words: List[str]) -> List[List[str]]:
        sol = []
        for top in words:
            leftover = words.copy()
            leftover.remove(top)
            for left in leftover:
                rightover = leftover.copy()
                rightover.remove(left)
                for right in rightover:
                    bottomover = rightover.copy()
                    bottomover.remove(right)
                    for bottom in bottomover:
                        if top[0] == left[0] and top[3] == right[0] and left[3] == bottom[0] and right[3] == bottom[3]:
                            sol.append([top, left, right, bottom])
        sol.sort()
        return sol


    def minOperations(self, s: str) -> int:
        arr = list(s)
        arr2 = arr.copy()
        arr2.sort()
        if arr == arr2:
            return 0
        if len(arr) < 3:
            return -1
        if arr2[0] == arr[0] or arr2[-1] == arr[-1]:
            return 1
        if arr2[0] == arr[-1] and arr2[-1] == arr[0] and not arr2[0] in arr2[1:] and not arr2[-1] in arr2[:-1]:
            return 3
        return 2

    def getHappyString(self, n: int, k: int) -> str:
        total_strings = 3*min((n-1),1)*2
        sol = ''
        if k > total_strings:
            return sol
        if k <= total_strings/3:
            sol += 'a'
            start = 1
            endPoit = total_strings/3
            for i in range(2,n+1):
                if k > (start + endPoit)/2:
                    sol += 'b'
                    start = (start + endPoit)/2
                else:
                    sol += 'c'
                    endPoit = (start + endPoit)/2
        if k > total_strings/3 and k <= total_strings/3*2:
            sol += 'b'
        if k > total_strings/3*2:
            sol += 'c'
        