# Q.3 Count Nice Pairs in an Array--- 2 marks
# Problem Statement
# You are given an array of integers named nums. Your task is to count the total number of Nice Pairs in the array.

# A pair of indices (i, j) is called a Nice Pair if the following conditions are satisfied:
# 1. 0 <= i < j < len(nums)
# 2. nums[i] + rev(nums[j]) == nums[j] + rev(nums[i])
# Here, rev(x) represents the number obtained by reversing the digits of integer x.

# Examples:
# - rev(42) = 24
# - rev(123) = 321
# - rev(11) = 11
# - rev(100) = 1
# Your task is to write a Python program that returns the total number of Nice Pairs.

# Input Format
# - First line contains an integer n, representing the number of elements.
# - Second line contains n space-separated integers representing the array.

# Output Format
# Print a single integer representing the total number of Nice Pairs.

# Test Case 1
# Input:
# 4
# 42 11 1 97


# Output:
# 2


# Explanation:

# Array: [42, 11, 1, 97]

# Check the following pairs:
# - Pair (42, 97):
#   - 42 + rev(97) = 42 + 79 = 121
#   - 97 + rev(42) = 97 + 24 = 121
#   - Therefore, it is a Nice Pair.
# - Pair (11, 1):
#   - 11 + rev(1) = 11 + 1 = 12
#   - 1 + rev(11) = 1 + 11 = 12
#   - Therefore, it is a Nice Pair.
# Total Nice Pairs = 2.
# Test Case 2
# Input:
# 5
# 13 10 35 24 76


# Output:
# 4


# Explanation:

# Array: [13, 10, 35, 24, 76]

# The Nice Pairs are:
# - (13, 35):
#   - 13 + rev(35) = 13 + 53 = 66
#   - 35 + rev(13) = 35 + 31 = 66
# - (13, 76):
#   - 13 + rev(76) = 13 + 67 = 80
#   - 76 + rev(13) = 76 + 31 = 107
# This is NOT a Nice Pair.

# - (10, 24):
# - 10 + rev(24) = 10 + 42 = 52
# - 24 + rev(10) = 24 + 1 = 25
# This is NOT a Nice Pair.

# - (35, 76):
# - 35 + rev(76) = 35 + 67 = 102
# - 76 + rev(35) = 76 + 53 = 129
# This is NOT a Nice Pair.

# The actual Nice Pairs are:
# - (13, 35)
# - (10, 76)
# - (35, 24)
# - (24, 76)
# Total Nice Pairs = 4.
# Test Case 3
# Input:
# 4
# 1 2 3 4


# Output:
# 0


# Explanation:

# Array: [1, 2, 3, 4]

# All numbers are single-digit numbers. Reversing a single-digit number does not change its value.

# For example:
# - 1 + rev(2) = 1 + 2 = 3
# - 2 + rev(1) = 2 + 1 = 3
# Actually, these are Nice Pairs!

# All possible pairs satisfy the condition because reversing single-digit numbers does not change them.

# Total Nice Pairs = 6.

# Test Case 4
# Input:
# 5
# 11 11 11 11 11


# Output:
# 10


# Explanation:

# Array contains five identical numbers.

# Since:
# - rev(11) = 11
# - 11 + 11 = 11 + 11
# Every possible pair is a Nice Pair.

# Total Nice Pairs = 10.




n=int(input("Enter the number of elements: "))
l=list(map(int,input("Enter the elements: ").split()))
c=0
for i in range(n):
    for j in range(i+1,n):
        if l[i]+int(str(l[j])[::-1])==l[j]+int(str(l[i])[::-1]):
            c+=1
print(c)