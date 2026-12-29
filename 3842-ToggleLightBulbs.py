'''
3842. Toggle Light Bulbs

You are given an array bulbs of integers between 1 and 100.
There are 100 light bulbs numbered from 1 to 100. All of them are switched off initially.

For each element bulbs[i] in the array bulbs:
If the bulbs[i]th light bulb is currently off, switch it on.
Otherwise, switch it off.

Return the list of integers denoting the light bulbs that are on in the end, sorted in ascending order. If no bulb is on, return an empty list.

Constraints:
1 <= bulbs.length <= 100
1 <= bulbs[i] <= 100

Test cases:
1. Input: bulbs = [10,30,20,10]
Output: [20,30]

2. Input: bulbs = [100,100]
Output: []
'''

class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        freq = {}
        for i in bulbs:
            if i not in freq:
                freq[i] = 1
            else:
                del freq[i]

        return sorted(freq.keys())
