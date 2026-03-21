"""
Let $a$ and $b$ be the solutions of the equation $2x^2-10x+5=0$. What is the value of $(2a-3)(4b-6)$?

Expanding the desired expression, we get $(2a-3)(4b-6)=8ab-12a-12b+18=8ab-12(a+b)+18$. This implies that we need the sum and product of the roots of the given equation, which are $10/2=5$ and $5/2$, respectively. Thus, the desired expression equals $\\left(8\\cdot \\frac{5}{2}\\right) - (12 \\cdot 5) + 18 = \\boxed{-22}$.
"""
import random

class Question():

    def initialization(self):
        self.a = random.randint(-10, 10)
        while self.a == 0:
            self.a = random.randint(-10, 10)
        self.b = self.a * random.randint(-10, 10)
        self.c = self.a * random.randint(-10, 10)

    def solution(self):
        
        return 8*(self.c/self.a)+12*(self.b/self.a)+18
        

    def generation(self):
        if self.b<0 and self.c<0:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2{self.b}x{self.c}=0$. What is the value of $(2a-3)(4b-6)$?"
        elif self.b<0 and self.c==0:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2{self.b}x=0$. What is the value of $(2a-3)(4b-6)$?"
        elif self.b<0 and self.c>0:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2{self.b}x+{self.c}=0$. What is the value of $(2a-3)(4b-6)$?"
        elif self.b==0 and self.c<0:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2{self.c}=0$. What is the value of $(2a-3)(4b-6)$?"
        elif self.b==0 and self.c==0:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2=0$. What is the value of $(2a-3)(4b-6)$?"
        elif self.b==0 and self.c>0:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2+{self.c}=0$. What is the value of $(2a-3)(4b-6)$?"
        elif self.b>0 and self.c<0:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2+{self.b}x{self.c}=0$. What is the value of $(2a-3)(4b-6)$?"
        elif self.b>0 and self.c==0:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2+{self.b}x=0$. What is the value of $(2a-3)(4b-6)$?"
        elif self.b>0 and self.c>0:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2+{self.b}x+{self.c}=0$. What is the value of $(2a-3)(4b-6)$?"
        else:
            question = f"Let $a$ and $b$ be the solutions of the equation ${self.a}x^2+({self.b})x+({self.c})=0$. What is the value of $(2a-3)(4b-6)$?"
        answer = self.solution()
        if answer % 1 == 0:
            answer = int(answer)
        return {"Question": question, "Answer": str(answer)}


if __name__ == "__main__":
    object = Question()
    object.initialization()
    print(object.generation())