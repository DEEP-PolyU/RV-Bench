""" 
In the complex plane, what is the length of the diagonal of the square with vertices $4$, $3+5i$, $-2+4i$, and $-1-i$?

Drawing the square in the complex plane, we see that 4 and $-2+4i$ are opposite vertices. The length of the diagonal is the magnitude of the difference of these numbers, $|4-(-2+4i)| = |6-4i| = \\sqrt{6^2 + 4^2} = \\boxed{2\\sqrt{13}}$.\n\n[asy]\nunitsize(0.5 cm);\n\npair A, B, C, D;\n\nA = (4,0);\nB = (3,5);\nC = (-2,4);\nD = (-1,-1);\n\ndraw(A--B--C--D--cycle);\n\ndot(\"$4$\", A, SE);\ndot(\"$3 + 5i$\", B, NE);\ndot(\"$-2 + 4i$\", C, NW);\ndot(\"$-1 - i$\", D, SW);\n[\/asy]\n\nAlternatively, we could note that 4 and $3+5i$ are adjacent vertices, so the square has side length $s = |4 - (3+5i)| = |1-5i| = \\sqrt{1^2 + 5^2} = \\sqrt{26}$. The diagonal then has length $s\\sqrt{2} = \\sqrt{26} \\cdot \\sqrt{2} = \\boxed{2\\sqrt{13}}$.
"""

# S2
from random import *
import math

class Question():
    def initialization(self):
        while True:
            self.A = complex(randint(-100, 100), randint(-100, 100))
            self.C = complex(randint(-100, 100), randint(-100, 100))
            if self.A.real != self.C.real and self.A.imag != self.C.imag:
                break
        self.B = complex(self.A.real, self.C.imag)
        self.D = complex(self.C.real, self.A.imag)

    def solution(self):
        
        dist = ((self.A.real - self.C.real) ** 2 + (self.A.imag - self.C.imag) ** 2) ** 0.5
        dist1 = dist + 1e-10
        dist2 = dist - 1e-10
        return "{:.2f}".format(dist1) + "; " + "{:.2f}".format(dist2)


    def generation(self):
        question = f"In the complex plane, what is the length of the diagonal of the square with vertices ${self.A}$, ${self.B}$, ${self.C}$, and ${self.D}$? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}


object = Question()
object.initialization()
print(object.generation())
