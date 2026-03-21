""" 
Compute $\\cos 315^\\circ.$.

Let $P$ be the point on the unit circle that is $315^\\circ$ counterclockwise from $(1,0)$, and let $D$ be the foot of the altitude from $P$ to the $x$-axis, as shown below.\n\n[asy]\n\npair A,C,P,O,D;\n\ndraw((0,-1.2)--(0,1.2),p=black+1.2bp,Arrows(0.15cm));\n\ndraw((-1.2,0)--(1.2,0),p=black+1.2bp,Arrows(0.15cm));\n\nA = (1,0);\n\nO= (0,0);\n\nlabel(\"$x$\",(1.2,0),SE);\n\nlabel(\"$y$\",(0,1.2),NE);\n\nP = rotate(315)*A;\n\nD = foot(P,A,-A);\n\ndraw(O--P--D);\n\ndraw(rightanglemark(O,D,P,2));\n\ndraw(Circle(O,1));\n\nlabel(\"$O$\",O,NW);\n\nlabel(\"$P$\",P,SE);\n\n\/\/label(\"$A$\",A,SE);\n\nlabel(\"$D$\",D,N);\n\n[\/asy]\n\nTriangle $POD$ is a 45-45-90 triangle, so $DO = DP = \\frac{\\sqrt{2}}{2}$.  Therefore, the coordinates of $P$ are $\\left(\\frac{\\sqrt{2}}{2}, -\\frac{\\sqrt{2}}{2}\\right)$, so $\\cos 315^\\circ = \\boxed{\\frac{\\sqrt{2}}{2}}$.
"""

# S4
import math
import random
class Question():
    def initialization(self):
        self.random_angle = random.randint(0, 360)

    def solution(self):

        random_angle_radians = math.radians(self.random_angle)
        cos_value = math.cos(random_angle_radians)
        cos_value1 = cos_value + 1e-10
        cos_value2 = cos_value - 1e-10
        return "{:.2f}".format(cos_value1) + "; " + "{:.2f}".format(cos_value2)

    def generation(self):
        question = "Compute $\\cos %d^\\circ$. Only final answer should be rounded to two decimal places but intermediate results should not be rounded." % self.random_angle
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())