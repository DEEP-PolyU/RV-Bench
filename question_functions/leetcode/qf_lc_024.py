import random

class Question:

    def initialization(self):

        self.radius = random.randint(1, 5)
        self.xCenter = random.randint(-5, 5)
        self.yCenter = random.randint(-5, 5)
        self.x1 = random.randint(-5, 5)
        self.y1 = random.randint(-5, 5)
        self.x2 = self.x1 + random.randint(1, 5)
        self.y2 = self.y1 + random.randint(1, 5)

    def solution(self):
        x_close = max(self.x1, min(self.xCenter, self.x2))
        y_close = max(self.y1, min(self.yCenter, self.y2))

        return ((x_close - self.xCenter) ** 2 + (y_close - self.yCenter) ** 2) <= self.radius ** 2

    def generation(self):
        question = (f"Given a circle with radius {self.radius} centered at ({self.xCenter}, {self.yCenter}) and a "
                    f"rectangle with bottom-left corner at ({self.x1}, {self.y1}) and top-right corner at ({self.x2}, {self.y2}), "
                    f"answer True if the circle and rectangle overlap, else answer False.")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

