class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        groups = {")": "(", "]": "[", "}": "{"}
        for x in s:
            if x in groups:
                if not stack or stack[-1] != groups[x]:
                    return False
                stack.pop()
            else:
                stack.append(x)
        
        return not stack 
            


            

        