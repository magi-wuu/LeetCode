class Solution(object):
    def isPalindrome(self, s):
        prs = ""
        for c in s.lower():
            if c.isalnum():
                prs += c
        i = 0
        j = len(prs)-1
        while i < len(prs)//2:
            if prs[i]==prs[j]:
                i +=1
                j -=1
            else:
                return False
        return True
            

        