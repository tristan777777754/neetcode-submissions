class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_len = 0

        for r in range(len(s)):
            if s[r] in count:
                count[s[r]] += 1
            else:
                count[s[r]] = 1
            
            # freq = max(countd.value())
            # leng = r - left + 1

            while (r - left + 1) - max(count.values()) > k:
                count[s[left]] -= 1
                left += 1 

            max_len = max(max_len, (r-left+1))

        return max_len


        