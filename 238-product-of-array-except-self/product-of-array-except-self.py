class Solution(object):
    def productExceptSelf(self, nums):
        sumlst = [1]*len(nums)
        prefix =1 
        for i in range(len(nums)):
            sumlst[i] = prefix
            prefix *= nums[i]
        suffix =1
        for i in range(len(nums)-1,-1,-1):
            sumlst[i] *= suffix
            suffix *= nums[i]
        return sumlst
            

        