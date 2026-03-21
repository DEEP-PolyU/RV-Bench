import random

class Question():

    def initialization(self):
        # Generate two random integers within a reasonable range
        self.num1 = random.randint(1, 1000)  # Range: 1 to 1000
        self.num2 = random.randint(1, 1000)  # Range: 1 to 1000

    def countOperations(self, num1, num2):
        count = 0
        while num1 != 0 and num2 != 0:
            if num1 >= num2:
                num1 -= num2
            else:
                num2 -= num1
            count += 1
        return count

    def solution(self):
        return self.countOperations(self.num1, self.num2)

    def generation(self):
        question = (
            f"Given two positive integers {self.num1} and {self.num2}, count the number of operations required to reduce one of them to zero. "
            f"In each operation, subtract the smaller number from the larger one. Return the total number of operations."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
