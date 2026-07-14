class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        # Sliding Window
        if not s:
            return 0
        l = 0
        r = 1
        max_len = 0
        window = s[l:r]
        n = len(s)
        while  r <  n:
            window = s[l:r]
            next_char = s[r]
            if s[r] in window:
                l += 1
            else:
                r += 1
            max_len = max(max_len, len(window))
        max_len = max(max_len, len(s[l:r+1]))
        
        return max_len
            