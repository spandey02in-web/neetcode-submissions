
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        s1_count = [0] * 26
        window_count = [0] * 26

        # Count characters in s1 and initial window of s2
        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord('a')] += 1
            window_count[ord(s2[i]) - ord('a')] += 1

        # Check initial window
        if s1_count == window_count:
            return True

        # Slide the fixed-size window
        for right in range(len(s1), len(s2)):

            # Add new character
            window_count[ord(s2[right]) - ord('a')] += 1

            # Remove character leaving the window
            left = right - len(s1)
            window_count[ord(s2[left]) - ord('a')] -= 1

            # Compare frequencies
            if s1_count == window_count:
                return True

        return False
