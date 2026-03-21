import random

class Question():

    def initialization(self):
        self.n = random.randint(10, 5000)

    def solution(self):
        sum_digits = 0
        product_digits = 1
        n = self.n

        while n > 0:
            digit = n % 10
            sum_digits += digit
            product_digits *= digit
            n //= 10

        return product_digits - sum_digits

    def generation(self):
        question = (f"Given the number {self.n}, what is the result of subtracting the sum of its digits from the "
                    f"product of its digits?")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

