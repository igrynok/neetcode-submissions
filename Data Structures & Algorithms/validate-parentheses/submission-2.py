class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        close_map = {
            ')':'(',
            '}':'{',
            ']':'['
            }

        for ch in s:
            if stack and ch in close_map:
                head = stack[-1]
                if head == close_map[ch]:
                    stack.pop()
                    continue
                else:
                    return False
            stack.append(ch)

        return not stack



        