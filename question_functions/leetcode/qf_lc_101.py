import random

class Question():

    def initialization(self):
        self.n = random.randint(1, 1000)
        self.t = random.randint(1, 100)

    def product_of_digits(self, num):
        product = 1
        while num > 0:
            product *= num % 10
            num //= 10
        return product

    def solution(self):
        n = self.n
        t = self.t

        while True:
            product = self.product_of_digits(n)
            if product % t == 0:
                return n
            n += 1

    def generation(self):
        question = (
            f"Find the smallest number greater than or equal to {self.n} "
            f"such that the product of its digits is divisible by {self.t}."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}


q = Question()
q.initialization()
result = q.generation()
print(result)