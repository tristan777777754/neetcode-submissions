class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums = sorted(nums)

        ans = []
        
        i = 0 
        j = i + 1 
        k = len(nums) - 1

        
       

        while i < len(nums):
            target = - nums[i]
            j = i + 1
            k = len(nums) - 1 

            if i > 0 and nums[i] == nums[i -1 ]:
                i += 1
                continue 

            while j < k:
                g = []

                if nums[j] + nums[k] == target:
                    g.append(nums[j])
                    g.append(nums[k])
                    g.append(nums[i])
                    ans.append(g)
                    j += 1 
                    k -= 1 
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1
                elif nums[j] + nums[k] < target:
                    j += 1
                elif nums[j] + nums[k] > target:
                    k -= 1 
            
            i += 1
        return ans 
 
                
        