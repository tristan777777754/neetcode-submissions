class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = list(s)
        clean = []

        for i in s:
            if i.isalnum():
                i = i.lower()
                clean.append(i)
        

        left = 0 
        right = len(clean) - 1

        for i in range(len(clean)):
            if clean[left] == clean[right]:
                left += 1
                right -= 1
            else:
                return False 
        return True 