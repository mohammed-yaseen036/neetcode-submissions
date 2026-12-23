class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(s) < len(t):
            return ""

        countT = {}
        for ch in t:
            countT[ch] = countT.get(ch, 0) + 1

        window = {}
        have, need = 0, len(countT)
        res, res_len = [-1, -1], float("inf")
        l = 0

        for r in range(len(s)):
            ch = s[r]
            window[ch] = window.get(ch, 0) + 1

            if ch in countT and window[ch] == countT[ch]:
                have += 1

            while have == need:
                if (r - l + 1) < res_len:
                    res = [l, r]
                    res_len = r - l + 1

                left_ch = s[l]
                window[left_ch] -= 1
                if left_ch in countT and window[left_ch] < countT[left_ch]:
                    have -= 1
                l += 1

        l, r = res
        return s[l : r + 1] if res_len != float("inf") else ""