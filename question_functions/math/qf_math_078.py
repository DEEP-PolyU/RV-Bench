""" 
Calculate $0^5 + (-1)^4$

Recall that 0 to any positive power is 0. Also recall that $(-a)^n=a^n$ if $n$ is even. Because 5 is positive and 4 is even, we can apply these rules to the given expression to get \\[0^5+(-1)^4=0+1^4=0+1=\\boxed{1}.\\]
"""
import random
# S3
class Question:
    def initialization(self):
        # 随机生成四个数值：两个基数和两个指数
        self.base1 = random.randint(-10, 10)
        self.exponent1 = random.randint(1, 10)
        self.base2 = random.randint(-10, 10)
        self.exponent2 = random.randint(1, 10)

    def solution(self):
        # 计算表达式的结果
        result1 = self.base1 ** self.exponent1
        result2 = self.base2 ** self.exponent2
        total = result1 + result2
        return total

    def generation(self):
        # 生成问题描述 幂运算 
        question = f"Calculate ${self.base1}^{self.exponent1} + {self.base2}^{self.exponent2}$."
        # 生成答案
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())