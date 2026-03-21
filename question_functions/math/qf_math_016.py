""" 
Daniel works at an electronics store, and he claims that the popularity of a television (measured in number of sales) is inversely proportional to its cost. If 15 customers buy a television that costs $\\$$1500, according to Daniel's theory, how many customers would buy a television that costs $\\$$2500?

Let the popularity of a television (or the number of customers who buy one) equal $p$, and let the cost of the television equal $c$. According to Daniel's theory, $p$ and $c$ are inversely proportional. Thus, $(p)(c)=k$ for some constant value $k$. If $p=15$ when $c=1500$, then $k=(15)(1500)=22500$. So when $c=2500$, \\begin{align*} (p)(c)&=k\n\\\\\\Rightarrow\\qquad (p)(2500)&=22500\n\\\\\\Rightarrow\\qquad p&=\\frac{22500}{2500}\n\\\\ &=\\boxed{9}.\n\\end{align*}According to Daniel's theory, 9 customers would buy the $\\$2500$ television.
"""

import random
from sympy import * 
# S2
class Question:
    def initialization(self):
        # 初始化常数
        self.initial_sales = random.randint(10, 100)
        self.initial_price = random.randint(10, 100)
        self.new_price = random.randint(self.initial_price, 100)
        

    def solution(self):
        self.constant = self.initial_sales * self.initial_price
        return self.constant // self.new_price

    def generation(self):
        # 生成问题描述和答案
        question = f"For an item in the store, the popularity is inversely proportional to its cost. If {self.initial_sales} customers buy this item that costs $\\$${self.initial_price}, according to the above theory, how many customers at most would buy this item that costs $\\$${self.new_price}?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())

