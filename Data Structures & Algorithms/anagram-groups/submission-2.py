class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def createAnagramId(s: str) -> str:
            """
            Creates an anagram ID from a string by counting frequencies of letters in a length 26 array 
            and then concatenating the numbers into a string.
            i.e. ammar -> arr[0 = 'a'] = 2, arr[12 = 'm'] = 2, arr[17 = 'r'] = 1 -> "20000000000020000100000000"
            """
            freq = [0] * 26
            for c in s:
                freq[ord(c) - ord('a')] += 1
            return ",".join([str(n) for n in freq])
        
        anagrams_by_id = defaultdict(list)
        for s in strs:
            anagram_id = createAnagramId(s)
            anagrams_by_id[anagram_id].append(s)

        return [group for group in anagrams_by_id.values()]
