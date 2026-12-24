class Solution(object):
    def twoSum(self, nums, target):
        hashmap = {}
        keys =[]
        vals =[]
        ans = []
        for num in nums:
            keys.append(num)
            vals.append(target-num)
        for i in range(len(keys)):
            if keys[i] in vals:
                if keys[i] == vals[i]:
                    if vals.count(vals[i])>=2:
                        ans.append(i)
                else:
                    ans.append(i)
        return ans