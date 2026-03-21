"""
Let $$x={4\\over{(\\sqrt5+1)(\\root 4\\of5+1)(\\root 8\\of5+1)(\\root\n{16}\\of5+1)}}.$$Find $(x+1)^{48}$.

Multiplying the top and bottom by $\\sqrt[16]{5} - 1$, we get a lot of simplification by difference-of-squares: \\[\\begin{aligned} x& = \\frac{4(\\sqrt[16]{5}-1)}{(\\sqrt{5}+1)(\\sqrt[4]{5}+1)(\\sqrt[8]{5}+1)(\\sqrt[16]{5}+1)(\\sqrt[16]{5}-1)} \\\\ &= \\frac{4(\\sqrt[16]{5}-1)}{(\\sqrt{5}+1)(\\sqrt[4]{5}+1)(\\sqrt[8]{5}+1)(\\sqrt[8]{5}-1)} \\\\ &= \\frac{4(\\sqrt[16]{5}-1)}{(\\sqrt{5}+1)(\\sqrt[4]{5}+1)(\\sqrt[4]{5}-1)} \\\\ &= \\frac{4(\\sqrt[16]{5}-1)}{(\\sqrt{5}+1)(\\sqrt{5}-1)} \\\\ &= \\frac{4(\\sqrt[16]{5}-1)}{4} = \\sqrt[16]{5} - 1. \\end{aligned}\\]Thus, \\[(x+1)^{48} = \\left(\\sqrt[16]{5}\\right)^{48} = 5^3 = \\boxed{125}.\\]
"""

from random import *

class Question:
    def initialization(self):
        self.base = randint(2, 10)

    def solution(self):
        return self.base**3

    def generation(self):
        question = "Let $$x={%d\\over{(\\sqrt%d+1)(\\root 4\\of%d+1)(\\root 8\\of%d+1)(\\root\n{16}\\of%d+1)}}.$$Find $(x+1)^{48}$." % (self.base-1, self.base, self.base, self.base, self.base)
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())