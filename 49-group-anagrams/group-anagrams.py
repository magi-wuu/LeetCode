class Solution(object):
    def groupAnagrams(self, strs):
        dct = defaultdict(list)
        for word in strs:
            freqlst = [0]*26
            for char in word:
                freqlst[ord(char)-ord('a')] += 1
            dct[tuple(freqlst)].append(word)
        return dct.values()
        