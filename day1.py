def count_appears_in_list(lst):
    count_dict = {}
    for item in lst:
        if item in count_dict:
            count_dict[item] += 1
        else:
            count_dict[item] = 1
    return count_dict

with open('day1.txt') as infile:
    lines = [int(line.strip()) for line in infile.readlines()]
    lines_count = count_appears_in_list(lines)
    ordered_lines_count = sorted(lines_count.items(), key=lambda x: x[1], reverse=True)
    print(f"Top 3 most common numbers: {ordered_lines_count[:3]}")
    print(f"Product of top 3 most common numbers: {ordered_lines_count[0][0] * ordered_lines_count[1][0] * ordered_lines_count[2][0]}")
    print(f"Top 3 least common numbers: {ordered_lines_count[-3:]}")
    print(f"Product of top 3 least common numbers: {ordered_lines_count[-3][0] * ordered_lines_count[-2][0] * ordered_lines_count[-1][0]}")