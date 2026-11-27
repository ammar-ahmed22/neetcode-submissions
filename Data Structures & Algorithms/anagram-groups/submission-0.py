class Solution:
    def char2num(self, c: str) -> int:
        return ord(c) - ord('a')

    def createFreqMap(self, s: str) -> str:
        """
        Creates a frequency map represented as a string for given string.
        Converts a string into a frequency array of length 26 where arr[0] = 1 means there is one 'a',
        arr[1] = 2 means there are 2 'b's etc.
        Converst that frequency array into a comma separated string
        """
        freq_map = [0] * 26
        for c in s:
            freq_map[self.char2num(c)] += 1
        return ",".join([str(num) for num in freq_map])
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_by_freq_map = {}
        for s in strs:
            freq_map = self.createFreqMap(s)
            if freq_map in anagrams_by_freq_map:
                anagrams_by_freq_map[freq_map].append(s)
            else:
                anagrams_by_freq_map[freq_map] = [s]
        return [value for value in anagrams_by_freq_map.values()]