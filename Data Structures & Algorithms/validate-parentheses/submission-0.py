
class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        mapping = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for char in s:

            # Opening bracket: push into stack
            if char in mapping.values():
                stack.append(char)

            # Closing bracket
            else:
                if not stack or stack[-1] != mapping[char]:
                    return False

                stack.pop()

        # Stack must be empty
        return len(stack) == 0
