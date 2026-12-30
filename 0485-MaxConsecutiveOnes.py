'''
485. Max Consecutive Ones - EASY
Given a binary array nums, return the maximum number of consecutive 1's in the array.

Constraints:
1 <= nums.length <= 105
nums[i] is either 0 or 1.
'''

class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = 0
        final_count = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
            elif  nums[i] == 0:
                if count >= final_count:
                    final_count = count
                count = 0
        
        if count >= final_count:
             final_count = count

        return final_count
