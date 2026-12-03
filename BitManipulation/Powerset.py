"""Given an integer array nums of unique elements, return all possible subsets (the power set).
The solution set must not contain duplicate subsets. Return the solution in any order.

Example 1:
Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

Example 2:
Input: nums = [0]
Output: [[],[0]]

Constraints:

1 <= nums.length <= 10
-10 <= nums[i] <= 10
All the numbers of nums are unique."""

# Taking input from the user to create the array !
n = int(input("Enter the length of the array :\n"))
arr=[]
for i in range(0,n,1):
    arr.append(int(input(f"Enter the {i}th index input value of array:\n")))
print(f"The array u entered :{arr}\n")

powerset = [] #The final answer / powerset
subsets_count = 1<<n #equals to 2**n (number of subsets / subsequences / cardinality of powerset)
for i in range(subsets_count):
    subset = [] #To generate subsequences
    for j in range(n):
        if i & (1<<j) != 0:
            subset.append(arr[j])
    powerset.append(subset)

print(f"The powerset / subsequences of the given array = {powerset}")