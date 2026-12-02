class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import Counter,defaultdict
        m=defaultdict(list)
        for i in strs:
            x=frozenset(Counter(i).items())
            m[x].append(i)
        return list(m.values())


        