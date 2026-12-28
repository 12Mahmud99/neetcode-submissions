class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        dsts={}
        for i in range(len(nums)):
            if nums[i] in dsts:
                if i-dsts[nums[i]]<=k:
                    return True
            dsts[nums[i]]=i
        return False