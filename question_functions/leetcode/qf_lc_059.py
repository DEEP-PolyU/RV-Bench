import random

class Question():

    def initialization(self):
        # Generate a random value for x within a reasonable range
        self.x = random.randint(1, 1000)  # Number of required apples: 1 to 1000

    def minimumPerimeter(self, x):
        l, r = 1, 1000000
        while l < r:
            b = (l + r) // 2
            if b * b * b * 4 + b * b * 6 + b * 2 >= x:
                r = b
            else:
                l = b + 1
        return l * 8

    def solution(self):
        return self.minimumPerimeter(self.x)

    def generation(self):
        question = (
            f"Given that you need to collect at least {self.x} apples from a square garden, "
            f"determine the minimum perimeter of the garden such that the total number of apples collected is at least {self.x}. "
            f"The garden is centered at the origin, and the number of apples at each point (i, j) is given by the formula |i| + |j|."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
