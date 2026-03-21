import random

class Question():

    def initialization(self):
        # Randomly generate the value for n within the specified range
        self.n = random.randint(1, 5)  # n represents the number of iterations of expansion

    def solution(self):
        # Use the formula to calculate the total number of colored cells
        n = self.n
        total_cells = n * n + (n - 1) * (n - 1)
        return total_cells

    def generation(self):
        # Generate question and solution
        question = (
            f"A pattern starts with a single colored cell at the center.\n"
            f"At each step, the pattern expands such that each cell from the previous step is surrounded by new cells.\n"
            f"After {self.n} steps, how many cells are colored in total?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}