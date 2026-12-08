#note to self: redo this one day - i can learn from this

from bisect import bisect_right

#part 1
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()
    freshness_ranges = []
    ingredient_ids = []
    for i, line in enumerate(input):
        if line == '':
            freshness_ranges = input[:i]
            ingredient_ids = input[i+1:]

    range_starts = []
    range_ends = []
    #build unionized ranges with 2 list
    #print(range_starts)
    #print(len(range_starts))
    for freshness_range in freshness_ranges:
        new_start = int(freshness_range.split('-')[0])
        new_end = int(freshness_range.split('-')[1])
        #print(f'range starts: {range_starts}')
        #print(f'len of range starts: {len(range_starts)}')
        if len(range_starts) == 0:
            range_starts.append(new_start)
            range_ends.append(new_end)
            continue

        #check if start inbetweena  range
        new_start_idx = bisect_right(range_starts, new_start)
        is_start_between_range = False
        if range_starts[max(new_start_idx -1,0)] <= new_start <= range_ends[max(new_start_idx -1,0)]:
            is_start_between_range = True
            new_start_idx = max(new_start_idx-1,0)

        #check if end inbetween a range
        new_end_idx = bisect_right(range_ends, new_end)
        is_end_between_range = False
        if new_end_idx < len(range_ends) and range_starts[new_end_idx] <= new_end <= range_ends[new_end_idx]:
            is_end_between_range = True


        if new_end_idx < new_start_idx:
            print("debiiiiigs")

        #merge necessarx ranges
        if is_start_between_range and is_end_between_range:
            print(f'new start id: {new_start_idx} and range_ends: {range_ends} and end_idx: {new_end_idx}')
            range_ends[new_start_idx] = range_ends[new_end_idx]
            del range_starts[min(new_start_idx, new_end_idx)+1:max(new_start_idx, new_end_idx)+1]
            del range_ends[min(new_start_idx, new_end_idx)+1:max(new_start_idx, new_end_idx)+1]
        if is_start_between_range and not is_end_between_range:
            if new_start_idx != new_end_idx:
                range_ends[new_start_idx] = new_end
                del range_starts[new_start_idx+1:new_end_idx]
                del range_ends[new_start_idx+1:new_end_idx:]
            else:
                if(new_end_idx == len(range_ends)):
                    range_ends.append(new_end)
                    range_starts.append(new_start)
                else:
                    range_ends[new_end_idx] = new_end
        if not is_start_between_range and is_end_between_range:
            if new_start_idx != new_end_idx:
                range_starts[new_end_idx] = new_start

                del range_starts[new_start_idx:new_end_idx]
                del range_ends[new_start_idx:new_end_idx]
            else:
                range_starts[new_start_idx] = new_start
        if not is_start_between_range and not is_end_between_range:
            if new_start_idx != new_end_idx:
                range_starts.insert(new_start_idx, new_start)
                range_ends.insert(new_start_idx, new_end)

                del range_starts[new_start_idx+1:new_end_idx+1]
                del range_ends[new_start_idx+1:new_end_idx+1]
            else:
                range_starts.insert(new_start_idx, new_start)
                range_ends.insert(new_end_idx, new_end)
        
    print(range_starts)
    print(range_ends)

    fresh_ingredients = 0
    #check each ingredient_id for freshness
    for ingredient_id in ingredient_ids:
        ingredient_idx = bisect_right(range_starts, int(ingredient_id)) - 1
        if ingredient_idx < 0:
            continue #its not fresh
        if range_starts[ingredient_idx] <= int(ingredient_id) <= range_ends[ingredient_idx]:
            fresh_ingredients += 1
    print(fresh_ingredients)


    #part 2
    all_fresh_ids = 0
    for i in range(len(range_starts)):
        all_fresh_ids += range_ends[i] + 1
        all_fresh_ids -= range_starts[i]
        print(f'range:{range_starts[i]}-{range_ends[i]} with count: {range_ends[i]-range_starts[i]+1}')
    print(all_fresh_ids)
        