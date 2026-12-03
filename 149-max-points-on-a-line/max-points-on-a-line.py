import math
from collections import defaultdict
class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n
        ans = 2
        for i in range(n):
            x1, y1 = points[i]
            slopes: defaultdict[tuple[int, int], int] = defaultdict(int)
            local_max = 0

            for j in range(i + 1, n):
                x2, y2 = points[j]
                dx = x2 - x1
                dy = y2 - y1
                if dx == 0:
                    key = (1, 0)
                elif dy == 0:
                    key = (0, 1)
                else:
                    g = math.gcd(abs(dy), abs(dx))
                    dy //= g
                    dx //= g
                    if dx < 0:
                        dy = -dy
                        dx =- dx
                    key = (dy, dx)

                slopes[key] += 1
                if slopes[key] > local_max:
                    local_max = slopes[key]
                ans = max(ans, local_max + 1)
        return ans
                    