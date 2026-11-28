import heapq
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        min_capital_heap = list(zip(capital, profits))
        heapq.heapify(min_capital_heap)
        max_profit_heap: list[int] = []
        for _ in range(k):
            while min_capital_heap and min_capital_heap[0][0] <= w:
                _, profit = heapq.heappop(min_capital_heap)
                heapq.heappush(max_profit_heap, -profit)
            if not max_profit_heap:
                break
            w += -heapq.heappop(max_profit_heap)
        return w