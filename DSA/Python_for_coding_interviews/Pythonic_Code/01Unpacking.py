# Unpacking Concept through example:

# coordinate1 = [2, 1]
# coordinate2 = [1, 0]
#
# x1, y1 = coordinate1
# x2, y2 = coordinate2
#
# slope = (y2 - y1) / (x2 - x1)
# print(slope)


# Problems based on unpacking:


def sum_3_numbers(triplet: list[int]) -> int:
    x1, y1, z1 = triplet
    sum = x1 + y1 + z1
    return sum


def volume_of_a_box(box: tuple[int, int, int]) -> int:
    l, b, h = box
    volume = l * b * h
    return volume


print(sum_3_numbers([2, 4, 6]))
print(volume_of_a_box((25, 15, 12)))
