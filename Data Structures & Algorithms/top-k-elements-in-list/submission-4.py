class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        nums = sorted(nums)

        count = {}

        for num in nums:
            if num not in count:
                count[num] = 1
            else:
                count[num] += 1
        
        ans = []

        for i in range(k):
            max_num = max(count, key = count.get) #　key = count.get (compare value but take key out )
            ans.append(max_num)
            del count[max_num]

        
        return ans

     
            