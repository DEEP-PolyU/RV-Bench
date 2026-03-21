import random
import heapq

class Question():

    def initialization(self):
        self.nop = random.randint(2,8)
        self.points = [(random.randint(-10, 10), random.randint(-10, 10)) for _ in range(self.nop)]
        self.K = random.randint(1, 4)

    def solution(self):
        heap = []

        for (x, y) in self.points:
            dist = -(x * x + y * y)
            if len(heap) == self.K:
                heapq.heappushpop(heap, (dist, x, y))
            else:
                heapq.heappush(heap, (dist, x, y))

        return [(x, y) for (dist, x, y) in heap]

    def generation(self):
        question = f"Given the points {self.points}, what are the {self.K} closest points to the origin?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
