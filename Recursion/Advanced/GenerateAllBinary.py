"""
Given an integer n. You need to generate all the binary strings of n characters representing bits.
Note: Return the strings in  ascending order.

Examples:

Input: n = 2
Output: [00, 01, 10, 11]
Explanation: As each position can be either 0 or 1, the total possible combinations are 4.

Input: n = 3
Output: [000, 001, 010, 011, 100, 101, 110, 111]
Explanation: As each position can be either 0 or 1, the total possible combinations are 8.

Constraints:
1 ≤ n ≤ 20
"""

#Taking input from the user
n = int(input("Enter the number of bits: "))

#Implementation
def solver(index, subset, result):
    if index >= len(subset):
        result.append("".join(subset))
        return

    subset[index] = "0"
    solver(index + 1, subset, result)
    subset[index] = "1"
    solver(index + 1, subset, result)

    return result

#Providing the output
result, subset = [], [0]*n
output = solver(0, subset, result)
print(f"The Binary Strings possible of {n} bits are = {output}")