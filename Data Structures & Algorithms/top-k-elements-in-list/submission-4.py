class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq  = [[] for i in range(len(nums) + 1)]

        for num in nums:
            # analogous to x = 1 + x
            count[num] = 1 + count.get(num, 0)

        for num, cnt in count.items():
            # keys in count are unique vals in nums
            # at highest count, put unique val 
            freq[cnt].append(num)   

        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
        

            