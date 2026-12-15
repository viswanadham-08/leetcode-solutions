class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        i = 0 
        j = len(nums) - 1 
        while i < j :
            if nums[i] % 2 == 0:
                i += 1 
            elif nums[j] % 2 != 0:
                j -= 1 
            else :
                temp = nums[i]
                nums[i] = nums[j]
                nums[j] = temp
                i += 1 
                j -= 1 
        return nums