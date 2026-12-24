class Solution(object):
    def isAnagram(self, s, t):
        freqdicts = {}
        freqdictt = {} 
        for char in s:
            freqdicts[char] = freqdicts.get(char,0)+1
        for char in t:
            freqdictt[char] = freqdictt.get(char,0)+1
        return freqdicts == freqdictt

        