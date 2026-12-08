
class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""

        for s in strs:
            result += str(len(s)) + "#" + s

        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = i

            # Find the separator '#'
            while s[j] != '#':
                j += 1

            # Get the length of the string
            length = int(s[i:j])

            # Extract the original string
            result.append(s[j + 1:j + 1 + length])

            # Move to the next encoded string
            i = j + 1 + length

        return result
