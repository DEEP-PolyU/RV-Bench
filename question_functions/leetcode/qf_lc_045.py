import random

class Question():

    def initialization(self):
        # Initialize the number of boxes (n) within a reasonable range
        self.n = random.randint(1, 10)  # n between 1 and 10

    def minimumBoxes(self, n: int) -> int:
        # Solution function to calculate the minimum number of boxes
        cur = i = j = 0
        while cur < n:
            j += 1
            i += j
            cur += i
        if cur == n:
            return i

        cur -= i
        i -= j
        j = 0
        while cur < n:
            j += 1
            cur += j
        return i + j

    def solution(self):

        return self.minimumBoxes(self.n)

    def generation(self):
        self.initialization()
        question = f"You are given a task to build a staircase-like structure using {self.n} boxes. " \
                   f"The structure is built as follows: the first level has 1 box, the second level has 2 boxes, " \
                   f"the third level has 3 boxes, and so on. Each level must be completely filled before moving to the next level. " \
                   f"What is the minimum number of boxes you need to build the structure?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}