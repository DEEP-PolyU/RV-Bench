""" 
What is the value of $b+c$ if $x^2+bx+c>0$ only when $x\\in (-\\infty, -2)\\cup(3,\\infty)$?

When $x<-2$ or $x>3$, we have $x^2+bx+c>0$. That means that $x^2+bx+c=0$ at $x=-2$ and $x=3$. So, the parabola has roots at -2 and 3, giving us $(x+2)(x-3)=0$. We can now write $x^2+bx+c=(x+2)(x-3)=x^2-x-6$. Thus, $b=-1$, $c=-6$, and $b+c=-1+(-6)=\\boxed{-7}$.
"""

# Q482.py
import random

# S5.
class Question:
    def initialization(self):
        self.root1 = random.randint(-10, 10)  # 第一个根
        self.root2 = random.randint(-10, 10)  # 第二个根

    def solution(self):
        # 根据根计算 b 和 c
        b = -(self.root1 + self.root2)  # b = - (r1 + r2)
        c = self.root1 * self.root2      # c = r1 * r2
        return b, c

    def generation(self):
        b, c = self.solution()
        question = (f"What is the value of $b+c$ if $x^2+bx+c>0$ only when $x\\in (-\\infty, {self.root1})\\cup({self.root2}, \\infty)$?")
        answer = f"{b + c}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())