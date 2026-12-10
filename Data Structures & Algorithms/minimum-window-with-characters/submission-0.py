
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(t) > len(s):
            return ""

        need = {}
        window = {}

        # Frequency count of characters in t
        for char in t:
            need[char] = need.get(char, 0) + 1

        have = 0
        required = len(need)

        left = 0
        min_len = float("inf")
        result = ""

        for right in range(len(s)):

            # Add current character to window
            char = s[right]

            if char in need:
                window[char] = window.get(char, 0) + 1

                # Character frequency requirement satisfied
                if window[char] == need[char]:
                    have += 1

            # Shrink window while it is valid
            while have == required:

                # Update minimum window
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    result = s[left:right + 1]

                # Remove left character
                left_char = s[left]

                if left_char in need:

                    if window[left_char] == need[left_char]:
                        have -= 1

                    window[left_char] -= 1

                left += 1

        return result
