"""
Close Enough — Amazon

Problem:
For each integer in keys, find the integer in values with the smallest
absolute difference. If multiple values have the same difference, choose
the smaller value. Return a dictionary mapping each key to its nearest value.

Example:
keys = [4, 12, 27]
values = [30, 10, 2]

Output:
{4: 2, 12: 10, 27: 30}
"""


def closest_mapping(keys: list[int], values: list[int]) -> dict[int, int]:
    result = {}

    for key in keys:
        # First compare absolute difference; if tied, choose smaller value.
        closest = min(values, key=lambda x: (abs(key - x), x))
        result[key] = closest

    return result


if __name__ == "__main__":
    keys = [5, 15, 5, 21]
    values = [20, 10, 0, 22]

    print(closest_mapping(keys, values))
    # Output: {5: 0, 15: 10, 21: 20}
