import random

class Question():

    def initialization(self):
        self.num_points = random.randint(4, 8)

        self.points = [(random.randint(0, 10), random.randint(0, 10)) for _ in range(self.num_points)]

    def solution(self):
        points = self.points
        hashmap = {}

        for single_point in points:
            if single_point[0] not in hashmap:
                hashmap[single_point[0]] = set()
            hashmap[single_point[0]].add(single_point[1])

        minimum_area = float('inf')

        for i in range(len(points)):
            for j in range(len(points)):
                x1, y1 = points[i]
                x2, y2 = points[j]

                if x1 != x2 and y1 != y2:
                    if y2 in hashmap[x1] and y1 in hashmap[x2]:
                        minimum_area = min(minimum_area, abs(x1 - x2) * abs(y1 - y2))

        return minimum_area if minimum_area != float('inf') else 0

    def generation(self):
        points_str = ', '.join([f"({x}, {y})" for x, y in self.points])
        question = f"Given a set of points: {points_str}, what is the minimum area of a rectangle that can be formed by these points?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
