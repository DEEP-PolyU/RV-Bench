""" 
What is 20$\\%$ of 50$\\%$ of 80?

$20\\%$ is $\\frac{1}{5}$, and $50\\%$ is $\\frac{1}{2}$.  So we are looking for\n\n$$80\\frac{1}{2}\\frac{1}{5}=\\frac{80}{10}=\\boxed{8}$$
"""
# Q453.py
import random

# S3.
class Question:
    def initialization(self):
        self.percent1 = random.randint(1, 100)  # 第一个百分比
        self.percent2 = random.randint(1, 100)  # 第二个百分比
        self.base = random.randint(100, 200)  # 基础值

    def solution(self):
        # 计算百分比
        part_of_base = (self.percent2 / 100) * self.base  # 计算50%的基础值
        result = (self.percent1 / 100) * part_of_base  # 计算20%的结果
        return "{:.2f}".format(result)

    def generation(self):
        result = self.solution()
        question = f"What is {self.percent1}$\\%$ of {self.percent2}$\\%$ of {self.base}? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = f"{result}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())