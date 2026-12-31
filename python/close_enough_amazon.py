"""
Close Enough — Amazon

Problem:
For each integer in keys, find the integer in values with the smallest
absolute difference. Return a dictionary mapping each key to its nearest
value.

Example:
keys = [4, 12, 27]
values = [30, 10, 2]

Output:
{4: 2, 12: 10, 27: 30}
"""


def closest_mapping(keys: list[int], values: list[int]) -> dict[int, int]:
    result = {}

    for key in keys:
        closest = min(values, key=lambda x: abs(key - x))
        result[key] = closest

    return result


if __name__ == "__main__":
    keys = [4, 12, 27]
    values = [30, 10, 2]

    print(closest_mapping(keys, values))
