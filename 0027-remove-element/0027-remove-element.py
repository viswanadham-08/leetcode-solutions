class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        n = len(nums)
        sort = []
        for i in range(n):
            if nums[i] == val:
                continue 
            else :
                sort.append(nums[i])
        nums[:] = sort
        k = len(sort)
        return k