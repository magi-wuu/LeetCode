class Solution(object):
    def findDisappearedNumbers(self, nums):
        n = len(nums)
        freqlst = [0]*(n+1)
        ans = []
        for num in nums:
            freqlst[num] += 1
        for i in range(1, n+1):
            if freqlst[i] == 0:
                ans.append(i)
        return ans
        