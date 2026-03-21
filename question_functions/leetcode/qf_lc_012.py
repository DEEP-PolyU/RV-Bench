import random

class Question():

    def initialization(self):

        self.n = random.randint(1, 20)

    def solution(self):
        if self.n == 1:
            return 1.0
        else:
            return 0.5

    def generation(self):
        question = (
            f"An airplane has {self.n} seats and {self.n} passengers. Each passenger has a ticket for a specific seat, "
            f"but the first passenger to board loses their ticket and sits randomly in one of the seats. "
            f"Each subsequent passenger sits in their assigned seat if it's available, or otherwise in a random empty seat. "
            f"What is the probability that the {self.n}-th passenger ends up in their assigned seat?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer:.1f}"}
