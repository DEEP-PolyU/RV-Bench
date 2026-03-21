import random
from math import sqrt, inf

class Question():

    def initialization(self):
        self.num_points = random.randint(4, 8)
        self.points = [(random.randint(1, 10), random.randint(1, 10)) for _ in range(self.num_points)]

    def solution(self):
        ans = inf
        seen = {}
        for i, (x0, y0) in enumerate(self.points):
            for x1, y1 in self.points[i+1:]:
                cx = (x0 + x1) / 2
                cy = (y0 + y1) / 2
                d2 = (x0 - x1) ** 2 + (y0 - y1) ** 2
                for xx, yy in seen.get((cx, cy, d2), []):

                    area = sqrt(((x0 - xx) ** 2 + (y0 - yy) ** 2) * ((x1 - xx) ** 2 + (y1 - yy) ** 2))
                    ans = min(ans, area)
                seen.setdefault((cx, cy, d2), []).append((x0, y0))
        return ans if ans < inf else 0

    def generation(self):
        points_str = ', '.join([f"({x}, {y})" for x, y in self.points])
        question = f"Given the following points: {points_str}, what is the minimum area of a rectangle that can be formed?"
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer:.2f}"}