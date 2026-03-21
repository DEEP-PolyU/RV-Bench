""" 
If $a+b=8$, $b+c=-3$, and $a+c= -5$, what is the value of the product $abc$?

Adding the first given equation to the second, we have $a+2b+c=5$. Then, subtracting the third given equation from this last equation, we get $2b=10$, so $b=5$. Plugging this value of $b$ into the first given equation, we find that $a=3$. Plugging this value of $a$ into the third given equation, we find that $c=-8$. Thus, the product $abc=3\\cdot5\\cdot-8=\\boxed{-120}$.
"""
# Q404.py
import random

# S7.
class Question:
    def initialization(self):
        self.a_plus_b = random.randint(-10, 10)   # a + b
        self.b_plus_c = random.randint(-10, 10)    # b + c
        self.a_plus_c = random.randint(-10, 10)     # a + c

    def solution(self):
        a_plus_2b_plus_c = self.a_plus_b + self.b_plus_c
        b = (a_plus_2b_plus_c - self.a_plus_c) // 2
        a = self.a_plus_b - b
        c = self.b_plus_c - b
        return a, b, c

    def generation(self):
        # 计算 a, b, c 的值
        a, b, c = self.solution()
        product = a * b * c

        question = f"If $a+b={self.a_plus_b}$, $b+c={self.b_plus_c}$, and $a+c={self.a_plus_c}$, what is the value of the product $abc$?"
        answer = f"{product}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())