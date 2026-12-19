class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = dict()

        for word in strs:
            sortedword = "".join(sorted(word))
            if sortedword in anagrams:
                anagrams[sortedword].append(word)
            else:
                anagrams[sortedword] = [word]
        
        return list(anagrams.values())