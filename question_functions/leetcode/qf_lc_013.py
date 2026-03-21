import random


class Question():

    def initialization(self):

        self.z = random.randint(3, 8)
        self.function_type = random.choice(["f(x, y) = x + y", "f(x, y) = x * y", "f(x, y) = x^2 + y^2"])

    def custom_function(self, x, y):
        if self.function_type == "f(x, y) = x + y":
            return x + y
        elif self.function_type == "f(x, y) = x * y":
            return x * y
        elif self.function_type == "f(x, y) = x^2 + y^2":
            return x ** 2 + y ** 2

    def solution(self):
        solutions = []
        max_range = 100
        for x in range(1, max_range + 1):
            for y in range(1, max_range + 1):
                if self.custom_function(x, y) == self.z:
                    solutions.append([x, y])
        return solutions

    def generation(self):
        question = (
            f"Given a custom function defined as {self.function_type}, find all pairs "
            f"(x, y) of positive integers such that f(x, y) = {self.z}. "
            "Both x and y are in the range [1, 100]."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

