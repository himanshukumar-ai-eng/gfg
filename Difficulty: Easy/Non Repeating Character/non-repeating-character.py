
class Solution:
    def nonRepeatingChar(self, s):
        freq = {}

        # Count frequency
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        # Find first non-repeating character
        for ch in s:
            if freq[ch] == 1:
                return ch

        return -1
