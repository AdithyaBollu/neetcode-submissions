class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramStore = {}
        stored = []

        for string in strs:
            sorted_string = "".join(sorted(string))

            if sorted_string in anagramStore:
                anagramStore[sorted_string].append(string)
            else:
                anagramStore[sorted_string] = [string]


        result = []

        for anagram in anagramStore:
            result.append(anagramStore[anagram])
        
        return result