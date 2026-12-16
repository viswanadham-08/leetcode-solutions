class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        pos = []
        neg = []
        for i in range(n):
            if nums[i] >= 0 : 
                pos.append(nums[i])
            else :
                neg.append(nums[i])
        new = []
        j = 0
        for i in range(n//2):
            new.append(pos[i])
            new.append(neg[i])
        nums[:] = new
        return nums

