'''
402. Remove K Digits - MED

Given string num representing a non-negative integer num, and an integer k, return the smallest possible integer after removing k digits from num.

Constraints:
1 <= k <= num.length <= 105
num consists of only digits.
num does not have any leading zeros except for the zero itself.

Test Cases:
1. Input: num = "1432219", k = 3
Output: "1219"

2. Input: num = "10200", k = 1
Output: "200"

3. Input: num = "10", k = 2
Output: "0"
'''

class Solution(object):
    def removeKdigits(self, num, k):
        """
        :type num: str
        :type k: int
        :rtype: str
        """
        count = 0
        ans = [num[0]]

        if k >= len(num):
            return "0"

        for i in range(1, len(num)):
            if count == k:
                ans.append(num[i:])
                break

            while count < k and ans and ans[-1] > num[i]:
                ans.pop()
                count+= 1
            ans.append(num[i])

        if count < k:
            ans = ans[:-(k-count)]

        string = ""
        j = 0
        while j < len(ans):
            for l in ans[j]:
                if l != "0" or string != "":
                    string += str(l)
            j+=1

        if string == "":
            return str(0)

        return string
