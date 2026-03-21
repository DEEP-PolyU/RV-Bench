""" 
What is the least value of $x$ that is a solution of $|{-x+3}|=7$?

In order to have $|{-x+3}| = 7$, we must have $-x + 3 = 7$ or $-x +3 = -7$.  The first equation gives us $x=-4$ as a solution and the second gives us $x = 10$, so the least value of $x$ that satisfies the equation is $\\boxed{-4}$.
"""
# Q489.py
import random

# S5.
class Question:
    def initialization(self):
        while True:
            self.a = random.randint(-10, 10)  # 绝对值方程中的常数 -1
            self.b = random.randint(-10, 10)  # 绝对值方程中的常数 3
            self.c = random.randint(-10, 10)  # 绝对值方程右侧的值 7
            if self.a != 0:
                break
    def solution(self):

        solutions = []

        x1 = (-self.c - self.b) / self.a
        solutions.append(x1)

        x2 = (self.c - self.b) / self.a
        solutions.append(x2)

        return solutions

    def generation(self):
        solutions = self.solution()
        least_value = "{:.2f}".format(min(solutions))
        question = f"What is the least value of $x$ that is a solution of $|{{{self.a}x + {self.b}}}|={self.c}$? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = f"{least_value}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())