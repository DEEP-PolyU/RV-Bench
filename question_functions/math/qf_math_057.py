
""" 
Determine the remainder of 54 (mod 6).

$54 = 9 \\cdot 6 + 0 \\Rightarrow 54 \\equiv \\boxed{0} \\pmod{6}$.
"""
# Q473.py
import random

# S3.
class Question:
    def initialization(self):
        self.number = random.randint(1, 100)  # 待计算的数字
        self.mod = random.randint(1, 10)        # 模数

    def solution(self):
        remainder = self.number % self.mod  # 计算余数
        return remainder

    def generation(self):
        remainder = self.solution()
        question = f"Determine the remainder of {self.number} (mod {self.mod})."
        answer = f"{remainder}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())