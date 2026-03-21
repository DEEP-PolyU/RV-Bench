""" 
Convert $634_7$ to a base 10 integer.

$634_7 = 6\\cdot7^2 + 3\\cdot7^1 + 4\\cdot7^0 = 294 + 21 + 4 = \\boxed{319}.$
"""
# Q410.py
import random

# S3.
class Question:
    def initialization(self):
        self.base_num = random.randint(100, 900)  # 直接使用整数
        self.base = random.randint(1, 10)

    def solution(self):
        # 将数字转换为对应的十进制值
        total = 0
        length = len(str(self.base_num))  # 获取数字的长度

        for i, digit in enumerate(str(self.base_num)):
            total += int(digit) * (self.base ** (length - i - 1))
        
        return total, length  # 返回总值和长度

    def generation(self):
        # 生成问题
        question = f"Convert ${self.base_num}_{self.base}$ to a base 10 integer."
        total, length = self.solution()  # 解算得到答案和长度

        # 构建详细的解题步骤
        solution_steps = " + ".join(
            f"{int(digit)} \\cdot {self.base}^{length - i - 1}" 
            for i, digit in enumerate(str(self.base_num))
        )
        solution_detail = (
            f"{self.base_num}_{self.base} = {solution_steps} = {total}"
        )
        # 返回问题和答案
        answer = f"{total}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())