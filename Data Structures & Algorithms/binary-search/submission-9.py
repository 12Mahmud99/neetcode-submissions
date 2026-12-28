class Solution:
    def recursiveSearch(self, l,r,nums,target):
        m = l+(r-l)//2
        if r <=l:
            return -1
        if target > nums[m]:
            return self.recursiveSearch(m+1,r,nums,target)
        elif target == nums[m]:
            return m
        elif target < nums[m]:
            return self.recursiveSearch(l,m,nums,target)
    
    def search(self, nums: List[int], target: int) -> int:
        return self.recursiveSearch(0,len(nums),nums,target)