from collections import defaultdict,deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        h=defaultdict(list)
        for i in wordList:
            for j in range(len(i)):
                h[i[:j]+'*'+i[j+1:]].append(i)
        q=deque([(beginWord,1)])
        vis=set(beginWord)
        #print(h)
        while q:
            n,l=q.popleft()
            for i in range(len(n)):
                p=n[:i]+"*"+n[i+1:]
                for ne in h[p]:
                    #print(ne)
                    if ne==endWord:
                        return l+1
                    if ne==n:
                        continue
                    if ne not in vis:
                        q.append((ne,l+1))
                        vis.add(ne)
        
        return 0



         