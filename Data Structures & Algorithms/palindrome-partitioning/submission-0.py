class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def is_palindrome(s):
            return s == s[::-1]

        def getCombos(start, path):
            if start == len(s):
                result.append(path[:])
                return
            
            for end in range(start+1, len(s) + 1):
                substring = s[start:end]
                if is_palindrome(substring):
                    path.append(substring)
                    getCombos(end, path)
                    path.pop()
        
        result = []

        getCombos(0, [])
        
        return result
        