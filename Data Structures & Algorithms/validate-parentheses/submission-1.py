class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        
        mapping = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for i in s:
            if i not in mapping:
                stack.append(i)
            else:
                if not stack:
                    return False
                else:
                    if stack[-1] == mapping[i]:
                        stack.pop()
                    else:
                        return False
        return not stack
        
        # if len(stack) == 0:
        #     return True
        # else:
        #     return False
                    



   