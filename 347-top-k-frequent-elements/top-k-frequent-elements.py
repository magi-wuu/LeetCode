class Solution(object):
    def topKFrequent(self, nums, k):
        dct = defaultdict(int)
        ans = []
        for num in nums:
            dct[num] += 1
        lst = sorted(dct.items(), key=lambda entry: -entry[1])
        for i in range(k):
            ans.append(lst[i][0])
        return ans
        