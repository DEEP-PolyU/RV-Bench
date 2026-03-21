import random

class Question():

    def initialization(self):
        self.n = random.randint(1, 30)
        self.k = random.randint(1, 5)

    def solution(self):
        count = 0
        for i in range(1, self.n + 1):
            if self.n % i == 0:
                count += 1
                if count == self.k:
                    return i
        return -1

    def generation(self):
        question = (f"Given two positive integers n = {self.n} and k = {self.k}, consider a list of all the factors of n "
                    f"sorted in ascending order. Answer the kth factor in this list or answer -1 if n has fewer than k factors.")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
