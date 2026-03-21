import random
from collections import defaultdict


class Question():

    def initialization(self):
        self.num_rectangles = random.randint(2, 10)
        self.rectangles = []

        base_width = random.randint(1, 10)
        base_height = random.randint(1, 10)
        self.rectangles.append([base_width, base_height])
        self.rectangles.append([base_width, base_height])
        for _ in range(self.num_rectangles - 2):
            width = random.randint(1, 10)
            height = random.randint(1, 10)
            self.rectangles.append([width, height])

    def interchangeableRectangles(self, rectangles):
        ratios = defaultdict(int)
        for x, y in rectangles:
            ratios[x / y] += 1
        res = 0
        for val in ratios.values():
            res += (val * (val - 1) // 2)
        return res

    def solution(self):
        return self.interchangeableRectangles(self.rectangles)

    def generation(self):
        question = (
            f"Given a list of rectangles with dimensions {self.rectangles}, count the number of pairs of interchangeable rectangles. "
            f"Two rectangles are interchangeable if they have the same width-to-height ratio. "
            f"answer the total number of such pairs."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])