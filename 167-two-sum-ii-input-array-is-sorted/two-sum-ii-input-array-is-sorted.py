class Solution(object):
    def twoSum(self, numbers, target):
        r=1
        l=len(numbers)
        while numbers[r-1]+numbers[l-1] != target:
            if numbers[r-1]+numbers[l-1] > target:
                l -= 1
            else:
                r += 1
        return [r, l]
        