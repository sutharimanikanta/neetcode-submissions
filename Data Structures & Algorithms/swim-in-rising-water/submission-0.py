import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        
        n = len(grid)
        dist = [[float("inf")] * n for _ in range(n)]
        dist[0][0] = grid[0][0]
        heap = [(grid[0][0], 0, 0)]  # (cost, r, c)
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        while heap:
            cost, r, c = heapq.heappop(heap)
            
            if r == n-1 and c == n-1:
                return cost
            
            if cost > dist[r][c]:
                continue
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                if 0 <= nr < n and 0 <= nc < n:
                    new_cost = max(cost, grid[nr][nc])
                    
                    if new_cost < dist[nr][nc]:
                        dist[nr][nc] = new_cost
                        heapq.heappush(heap, (new_cost, nr, nc))




