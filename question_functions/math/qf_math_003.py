""" 
Find the least value of $b$ such that $b^2+2b-15 \\le 0$.

We factor the quadratic, getting $(b+5)(b-3) \\le 0$. The expression is equal to $0$ when $b=3 \\text{ or } -5$.  When $b \\le -5$ or $b \\ge 3$, the quadratic is positive. When $-5 \\le b \\le 3$, the quadratic is non-positive. Therefore, $b=\\boxed{-5}$ is the least value of $b$ for which $b^2 +2b - 15 \\le 0$.
"""
# Q417.py
import random
import math

# S4.
class Question:
    def initialization(self):
        while True:
            self.a = random.randint(1, 10) # must larger than 0
            self.b = random.randint(-10, 10)
            self.c = random.randint(-10, 10)
            discriminant = self.b**2 - 4 * self.a * self.c
            if discriminant >= 0:
                break

    def solution(self):
        discriminant = self.b**2 - 4 * self.a * self.c

        if discriminant < 0:
            return None

        root1 = (-self.b + math.sqrt(discriminant)) / (2 * self.a)
        root2 = (-self.b - math.sqrt(discriminant)) / (2 * self.a)

        if root1 > root2:
            root1, root2 = root2, root1

        if self.a > 0:
            return root1
        else:
            return root2

    def generation(self):
        least_value = self.solution()
        question = "Find the least value of $b$ such that $%db^2 + %db + %d \\le 0$. Only final answer should be rounded to two decimal places but intermediate results should not be rounded." % (self.a, self.b, self.c)
        answer = "{:.2f}".format(least_value + 1e-10) + "; " + "{:.2f}".format(least_value - 1e-10)
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())