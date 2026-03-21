""" 
Let $f(x) = x^7 + ax^3 + cx$  If $f(5) = 3,$ then find $f(-5).$

$f$ is an odd function, hence $f(x) = -f(-x)$. So $f(5) = -f(-5)$, which means $f(-5) = -f(5) = \\boxed{-3}.$
"""
import random
# S2
class Question:
    def initialization(self):
        self.odd = random.choice([True, False])
        if self.odd:
            self.c1  = random.choice([5, 7, 9, 11])
            self.c2  = random.choice([1, 3, 5, 7]) 
            while self.c2 >= self.c1: 
                self.c2 = self.c2 - 2
            self.c3  = random.choice([1, 3, 5, 7])
            while self.c3 >= self.c2: 
                self.c3 = self.c3 - 2
        else:
            self.c1  = random.choice([4, 6, 8, 10])
            self.c2  = random.choice([2, 4, 6, 8])
            while self.c2 >= self.c1: 
                self.c2 = self.c2 - 2
            self.c3  = random.choice([2, 4, 6, 8])
            while self.c3 >= self.c2: 
                self.c3 = self.c3 - 2
        self.a = random.randint(1, 10)

        self.x = random.randint(1, 10)
        self.fx = random.randint(1, 20)
    
    def solution(self):
        if self.odd:
            return -self.fx
        else:
            return self.fx


    def generation(self):
        # 生成问题描述
        question = f"Let $f(x) = {self.a}x^{self.c1} + bx^{self.c2} + cx^{self.c3}. If $f({self.x}) = {self.fx},$ then find $f(-{self.x}).$"
        # 计算答案
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())

