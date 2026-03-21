import random

class Question():

    def initialization(self):
        self.S = self.random_rational()
        self.T = self.random_rational()

    def random_rational(self):
        integer_part = random.randint(1, 9)
        non_repeating = str(random.randint(1, 99))
        repeating = str(random.randint(1, 9))
        return f"{integer_part}.{non_repeating}({repeating})"

    def solution(self):
        def f(s):
            i = s.find('(')
            if i >= 0:
                s = s[:i] + s[i + 1:-1] * 20
            return float(s[:20])

        return f(self.S) == f(self.T)

    def generation(self):
        question = f"Are the two rational numbers S = {self.S} and T = {self.T} equal? Answer True if so, else False."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
