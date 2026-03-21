""" 
Let $f(x) = 2x-3$ and $g(x) = x+1$. What is the value of $g(f(5)-1)$?

We have $f(5) = 2(5) -3 = 7$, so $g(f(5)-1) = g(7-1) = g(6) = 6+1 = \\boxed{7}$.
"""
import random

# S2
class Question:
    def initialization(self):
        self.f_a = random.randint(2, 10)
        self.f_b = random.randint(1, 10)
        self.g_a = random.randint(2, 10)
        self.g_b = random.randint(1, 10)
        self.x = random.randint(1, 10)
        self.constant = random.randint(1, 10)
    def f(self, x):
        return self.f_a * x + self.f_b

    def g(self, x):
        return self.g_a * x + self.g_b

    def solution(self):

        f_x = self.f_a * self.x + self.f_b
        f_x_plus_constant = f_x + self.constant
        g_f_x_plus_constant = self.g_a * f_x_plus_constant + self.g_b
        return g_f_x_plus_constant

    def generation(self):
        question = f"Let $f(x) = {self.f_a}x+{self.f_b}$ and $g(x) = {self.g_a}x+{self.g_b}$. What is the value of g(f({self.x})+{self.constant})?"
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())
