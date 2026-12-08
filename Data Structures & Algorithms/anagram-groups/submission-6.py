class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        

        count = {}

        for word in strs:
            key = ''.join(sorted(word))
            if key not in count:
                count[key] = [word]
            else:
                count[key].append(word)

        ans = []
        for key in count:
            ans.append(count[key])

        return ans
      
      

            


        