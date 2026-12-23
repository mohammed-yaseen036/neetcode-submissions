class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_freq = 0
        best = 0

        for right in range(len(s)):
            ch = s[right]
            count[ch] = count.get(ch, 0) + 1
            if count[ch] > max_freq:
                max_freq = count[ch]

            # Shrink window until replacements needed <= k
            while (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1

            window_len = right - left + 1
            if window_len > best:
                best = window_len

        return best