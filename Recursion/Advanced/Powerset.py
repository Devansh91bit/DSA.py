"""Given an integer array nums of unique elements, return all possible subsets (the power set).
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

powerset = [] #The final answer / Powerset
subset = [] #To store sub-sequences 

#Function to provide the subsets / sub-sequences
def solution(index, subset):
    if index >= n: #base condition 
        powerset.append(subset.copy())
        return
    subset.append(arr[index])
    solution(index + 1, subset)
    subset.pop()
    solution(index + 1, subset)

solution(0, subset)
print(f"The powerset / subsequences of the given array = {powerset}")