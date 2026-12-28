class Solution:
    def recSearch(self,l,r,nums,target):
        m = l+(r-l)//2
        if r<=l:
            if target > nums[r-1]:
                return r
            else:
                return l

        if target > nums[m]:
            return self.recSearch(m+1,r,nums,target)
        elif target < nums[m]:
            return self.recSearch(l,m,nums,target)
        elif target == nums[m]:
            return m
    def searchInsert(self, nums: List[int], target: int) -> int:
        return self.recSearch(0,len(nums),nums,target)