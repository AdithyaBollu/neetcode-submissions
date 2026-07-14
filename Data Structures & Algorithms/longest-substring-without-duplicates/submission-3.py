class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        last_index = 0
        next_index = 1


        max_len = 0
        while next_index < len(s):
            window = s[last_index:next_index]
            print(window)
            if s[next_index] not in window:
                next_index += 1
            else:
                last_index += 1

            if max_len < len(window):
                max_len = len(window)
        
        window = s[last_index:next_index]
        if max_len < len(window):
            max_len = len(window)

        return max_len