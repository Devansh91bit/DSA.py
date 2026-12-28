"""
Given an array arr[] of non-negative integers and an integer target, count all subsets of the array whose sum is equal to the given target.

Examples:

Input: arr[] = [5, 2, 3, 10, 6, 8], target = 10
Output: 3
Explanation: The subsets {5, 2, 3}, {2, 8}, and {10} sum up to the target 10.

Input: arr[] = [2, 5, 1, 4, 3], target = 10
Output: 3
Explanation: The subsets {2, 1, 4, 3}, {5, 1, 4}, and {2, 5, 3} sum up to the target 10.

Constraints:
1 ≤ arr.size() ≤ 103
0 ≤ arr[i], target ≤ 103
"""

#Taking user input
n = int(input("Enter the length of the array : "))
arr = [0]*n
for i in range(n):
    arr[i] = int(input(f"Enter the {i}th element : "))
target = int(input("Enter the target (sum) required for subsets : "))
print(f"The array you entered = {arr}. The target sum for subsets = {target}")

#Implementation
def solver(index, subset, total, target, arr):
    if index >= len(arr):
        if total == target:
            return 1
        else: return 0

    elif total > target:
        return 0

    subset.append(arr[index])
    v1 = solver(index+1, subset, total + arr[index], target, arr)
    subset.pop()
    v2 = solver(index+1, subset, total, target, arr)

    return v1 + v2

#Providing output
counts = solver(0, [], 0, target, arr)
print(f"The total number of subsets whose sum = {target} in the given array are = {counts} !")
