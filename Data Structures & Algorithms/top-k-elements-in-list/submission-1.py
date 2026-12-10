class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        mapp = {}

        for i in range(len(nums)):
            if nums[i] in mapp :
                mapp[nums[i]] += 1
            else:
                mapp[nums[i]] = 1
        sorted_list = sorted(mapp.items(),key = lambda x:x[1],reverse = True)

        result = []

        for item in sorted_list[:k]:
            result.append(item[0])
        return result        


        