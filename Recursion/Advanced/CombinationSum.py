"""
Given an array of distinct integers candidates and a target integer target, return a list of all unique combinations of candidates where the chosen numbers sum to target. You may return the combinations in any order.
The same number may be chosen from candidates an unlimited number of times. Two combinations are unique if the frequency of at least one of the chosen numbers is different.
The test cases are generated such that the number of unique combinations that sum up to target is less than 150 combinations for the given input.

Example 1:
Input: candidates = [2,3,6,7], target = 7
Output: [[2,2,3],[7]]
Explanation:
2 and 3 are candidates, and 2 + 2 + 3 = 7. Note that 2 can be used multiple times.
7 is a candidate, and 7 = 7.
These are the only two combinations.

Example 2:
Input: candidates = [2,3,5], target = 8
Output: [[2,2,2,2],[2,3,3],[3,5]]

Example 3:
Input: candidates = [2], target = 1
Output: []

Constraints:
1 <= candidates.length <= 30
2 <= candidates[i] <= 40
All elements of candidates are distinct.
1 <= target <= 40
"""

#Taking user input
n = int(input("Enter the length of the candidates array: "))
candidates = [0]*n
for i in range(n):
    candidates[i] = int(input(f"Enter the {i}th element of the candidates array: "))
target = int(input("Enter the target to search for : "))
print(f"The candidates array entered = {candidates} and the target is {target}.")

#Implementation
def solver(index, subset, total, arr, target, result):
    if index >= len(arr):
        if total == target:
            result.append(subset.copy())
            return
        else:return
    elif total > target:
        return

    subset.append(arr[index])
    solver(index, subset, total + arr[index], arr, target, result)
    subset.pop()
    solver(index + 1, subset, total, arr, target, result)

    return result

answer = solver(0, [], 0, candidates, target, [])
print(f"The possible unique combinations are = {answer}")