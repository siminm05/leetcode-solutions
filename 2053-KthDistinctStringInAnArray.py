'''
2053. Kth Distinct String in an Array - EASY

A distinct string is a string that is present only once in an array.
Given an array of strings arr, and an integer k, return the kth distinct string present in arr. If there are fewer than k distinct strings, return an empty string "".

Note that the strings are considered in the order in which they appear in the array.

Constraints:
1 <= k <= arr.length <= 1000
1 <= arr[i].length <= 5
arr[i] consists of lowercase English letters.
'''

def soln(arr, k):
    freq = {}
    for i in range(len(arr)):
        if arr[i] not in freq:
            freq[arr[i]] = 1
        else:
            freq[arr[i]] += 1

    ans = []
    for j in freq:
        if freq[j] == 1:
            ans.append(j)

    if k > len(ans):
        return ""
    return ans[k-1]

def main():
    arr = ["d", "b", "c", "b", "c", "a"]
    k = 2
    #arr = ["aaa","aa","a"], k = 1
    #arr = ["a", "b", "a"], k = 3
    print(soln(arr, k))


main()
