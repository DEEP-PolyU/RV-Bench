import random
import math

class Question():

    def initialization(self):
        self.num_points = random.randint(2, 6)
        self.points = [[random.randint(-10, 10), random.randint(-10, 10)] for _ in range(self.num_points)]
        self.r = random.randint(1, 10)

    def solution(self):
        ans = 1
        for x, y in self.points:
            angles = []
            for x1, y1 in self.points:
                if (x1 != x or y1 != y) and (d := math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)) <= 2 * self.r:
                    angle = math.atan2(y1 - y, x1 - x)
                    delta = math.acos(d / (2 * self.r))
                    angles.append((angle - delta, +1))  # Entry
                    angles.append((angle + delta, -1))  # Exit
            angles.sort(key=lambda x: (x[0], -x[1]))
            val = 1
            for _, entry in angles:
                ans = max(ans, val := val + entry)
        return ans

    def generation(self):
        question = (f"Given {self.num_points} points on a 2D plane at coordinates {self.points} and a dartboard of"
                    f" radius {self.r}, what is the maximum number of points that can be enclosed by the dartboard when "
                    f"it is placed optimally?")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
