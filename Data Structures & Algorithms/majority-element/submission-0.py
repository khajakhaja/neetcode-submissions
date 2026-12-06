class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        mapp = {}

        n = len(nums)

        for i in range(len(nums)):
            if nums[i] in mapp:
                mapp[nums[i]] += 1
            else:
                mapp[nums[i]] = 1

        mid = n//2

        for key,value in mapp.items():
            if value > mid:
                return key                     
        return key        