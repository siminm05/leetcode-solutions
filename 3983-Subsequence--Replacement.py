'''
3983. Subsequence After One Replacement - MED
You are given two strings s and t consisting of lowercase English letters.
You may choose at most one index in s and replace the character at that index with any lowercase English letter.
Return true if it is possible to make s a subsequence of t; otherwise, return false.

Constraints:
1 <= s.length, t.length <= 105
s and t consist only of lowercase English letters.
'''


from operator import truediv

def subsequence(new_word, t):
    i = 0
    j = 0
    while i < len(new_word):
        if new_word[i] in t[j:len(t)]:
            j = t.index(new_word[i], j) + 1
            i += 1
        else:
            return False

    return True

def soln(s,t):
    if subsequence(s, t):
        return True

    in_t = []
    for i in t:
        if i not in in_t:
            in_t.append(i)

    for j in range(0, len(s)):
        for k in range(0, len(in_t)):
            copy_s = list(s)
            copy_s[j] = in_t[k]
            new_word = "".join(copy_s)
            if subsequence(new_word, t):
                return True
    return False

def main():
    s = "cat"
    t = "chat"
    print(soln(s, t))

main()
