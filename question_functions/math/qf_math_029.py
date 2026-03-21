""" 
The complex numbers $a$ and $b$ satisfy\n\\[a + \\overline{b} = 2 - 7i.\\]Find $\\overline{a} + b.$

Taking the conjugate of both sides, we get\n\\[\\overline{a + \\overline{b}} = \\overline{2 - 7i} = 2 + 7i.\\]But $\\overline{a + \\overline{b}} = \\overline{a} + \\overline{\\overline{b}} = \\overline{a} + b,$ so\n\\[\\overline{a} + b = \\boxed{2 + 7i}.\\]
"""
# Q429.py
import random

# S3.
class Question:
    def initialization(self):
        while True:
            self.a = random.randint(-10, 10)
            self.b = random.randint(-10, 10)
            self.ab_product = complex(self.a, self.b)
            if self.a != 0 and self.b != 0:
                break

    def solution(self):
        # 计算共轭
        real_part = self.ab_product.real
        imaginary_part = self.ab_product.imag
        # 取共轭，返回结果
        return complex(real_part, -imaginary_part)

    def generation(self):
        result = self.solution()
        if self.ab_product.imag < 0:
            sign = '-'
        else:
            sign = '+'
            
        question = (
            "The complex numbers $a$ and $b$ satisfy\n"
            f"\\[a \\overline{{b}} = {self.ab_product.real} {sign} {abs(self.ab_product.imag)}i.\\]"
            "Find $\\overline{a} b.$"
        )
        answer = f"{int(result.real)} + {int(result.imag)}i"
        answer = answer.replace('+ -', '- ') 
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())

# a+bi or a + bi pls determine this answer