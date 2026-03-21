import random
import math

class Question():

    def initialization(self):
        # Generate a random integer n within a reasonable range
        self.n = random.randint(1, 100)  # Range: 1 to 100

    def isThree(self, n):
        primes = {3:1, 5:1, 7:1, 11:1, 13:1, 17:1, 19:1, 23:1, 29:1, 31:1, 37:1, 41:1, 43:1, 47:1, 53:1, 59:1, 61:1, 67:1, 71:1, 73:1, 79:1, 83:1, 89:1, 97:1}
        if n == 4:
            return True
        else:
            a = math.sqrt(n)
            if a in primes:
                return True
            else:
                return False

    def solution(self):
        return self.isThree(self.n)

    def generation(self):
        question = (
            f"Given an integer {self.n}, determine if it has exactly three divisors. "
            f"Answer True if it has exactly three divisors, otherwise answer False."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
