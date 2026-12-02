import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones=list(map(lambda x:-x,stones))
        heapq.heapify(stones)
        while len(stones)>1:
            x=heapq.heappop(stones)
            y=heapq.heappop(stones)
            if x==y:
                continue
            elif x<y:
                heapq.heappush(stones,x-y)
        return abs(heapq.heappop(stones)) if stones else 0
            
            

        