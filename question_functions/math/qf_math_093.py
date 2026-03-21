# Q677.py
"""
Question
"Line $l$ is a straight line. What is the value of $x$ in the diagram? [asy]\n\nsize(150); defaultpen(linewidth(0.8)); import geometry;\n\ndraw(origin--(10,0),Arrows);\n\npair X = (5,0) + 5*dir(74);\n\ndraw((5,0)--X,EndArrow);\n\nlabel(\"$x + 26^\\circ$\",(5,0),NE);\n\nlabel(\"$2x+10^\\circ$\",(5,0),NW);\n\nlabel(\"$l$\",(0,0),NW);\n\n[\/asy]"
Solution
"Since the two angles together form a line, we have $(x + 26^\\circ)+ (2x+10^\\circ) = 180^\\circ$.  Simplifying gives $3x + 36^\\circ = 180^\\circ$, so $3x = 144^\\circ$ and $x = \\boxed{48^\\circ}$."
"""
from random import *

# S5.
class Question:
   
    def initialization(self):
        self.coef1 = randint(100, 150)
        self.coef2 = random()
        self.coef3 = randint(10, 40)
        self.coef4 = randint(1, 30)

    def solution(self):
        x = (180 - self.coef3 - self.coef4) / 3
        x1 = x+1e-10
        x2 = x-1e-10
        return "{:.2f}".format(x1) + "^\\circ" + "; " + "{:.2f}".format(x2) + "^\\circ"

    def generation(self):
        question = "Line $l$ is a straight line. What is the value of $x$ in the diagram? ($x$ ends with $^\\circ$) [asy]\n\nsize(%d); defaultpen(linewidth(%f)); import geometry;\n\ndraw(origin--(10,0),Arrows);\n\npair X = (5,0) + 5*dir(74);\n\ndraw((5,0)--X,EndArrow);\n\nlabel(\"$x + %d^\\circ$\",(5,0),NE);\n\nlabel(\"$2x+%d^\\circ$\",(5,0),NW);\n\nlabel(\"$l$\",(0,0),NW);\n\n[/asy]" % (self.coef1, self.coef2, self.coef3, self.coef4)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())

