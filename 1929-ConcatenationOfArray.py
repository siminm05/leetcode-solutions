'''
1929. Concatenation of Array - EASY
Given an integer array nums of length n, you want to create an array ans of length 2n where ans[i] == nums[i] and ans[i + n] == nums[i] for 0 <= i < n (0-indexed).

Specifically, ans is the concatenation of two nums arrays.
Return the array ans.

Constraints:
n == nums.length
1 <= n <= 1000
1 <= nums[i] <= 1000
'''

class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        ans = []
        for i in range(0, len(nums)):
            ans.append(nums[i])
        
        for j in range(0, len(nums)):
            ans.append(nums[j])

        return ans
        
