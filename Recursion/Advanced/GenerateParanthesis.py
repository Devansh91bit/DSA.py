"""
Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
Example 1:
Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]

Example 2:
Input: n = 1
Output: ["()"]
 
Constraints:
1 <= n <= 8
"""

#Taking input from the user
n = int(input("Enter the number of pairs of brackets : "))

#Implementation
def solver(index, subset, total, result):
    if index >= len(subset):
        if total == 0:
            result.append("".join(subset))
            return
        else: return

    elif total < 0 or total > (len(subset)//2):
        return

    subset[index] = "("
    solver(index + 1, subset, total + 1, result)
    subset[index] = ")"
    solver(index + 1, subset, total - 1, result)

    return result

#Providing the output
result, subset = [], [0]*(2*n)
output = solver(0, subset, 0, result)
print(f"The valid paranthesis that can be formed using {n} pairs = {output}")