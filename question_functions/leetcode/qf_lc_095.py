import random


class Question():

    def initialization(self):
        # Generate random start and finish coordinates within the range [1, 10]
        self.sx = random.randint(1, 10)
        self.sy = random.randint(1, 10)
        self.fx = random.randint(1, 10)
        self.fy = random.randint(1, 10)

        # Ensure the generated time `t` allows for the solution
        width = abs(self.sx - self.fx)
        height = abs(self.sy - self.fy)
        self.t = random.randint(max(width, height), max(width, height) + 5)

    def solution(self):
        # Calculate whether the destination is reachable within time `t`
        width = abs(self.sx - self.fx)
        height = abs(self.sy - self.fy)
        if width == 0 and height == 0 and self.t == 1:
            return False
        return self.t >= max(width, height)

    def generation(self):
        # Generate the question
        question = (
            f"Starting at cell ({self.sx}, {self.sy}), determine if it is possible to "
            f"reach cell ({self.fx}, {self.fy}) in exactly {self.t} time steps. "
            "You can move one step horizontally, vertically, or diagonally in one unit of time."
        )
        # Compute the answer
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
