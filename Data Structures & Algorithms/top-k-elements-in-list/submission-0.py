class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import heapq 
        from collections import Counter
        n=Counter(nums)
        heap=[(-count,num) for num,count in n.items()] 
        heapq.heapify(heap)
        p=[]
        while k:
            q,w=heapq.heappop(heap)
            p.append(w)
            k-=1
        return p