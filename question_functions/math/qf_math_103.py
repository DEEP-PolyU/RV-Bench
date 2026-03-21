""" 
In coordinate space, $A = (-2,3,5),$ $B = (7,0,-1),$ $C = (-3,-2,-5),$ and $D = (3,4,7).$  Find the intersection point of lines $AB$ and $CD.$

Let $\\mathbf{a} = \\begin{pmatrix} -2 \\\\ 3 \\\\ 5 \\end{pmatrix},$ $\\mathbf{b} = \\begin{pmatrix} 7 \\\\ 0 \\\\ -1 \\end{pmatrix},$ $\\mathbf{c} = \\begin{pmatrix} -3 \\\\ -2 \\\\ -5 \\end{pmatrix},$ and $\\mathbf{d} = \\begin{pmatrix} 3 \\\\ 4 \\\\ 7 \\end{pmatrix}.$  Then line $AB$ is parameterized by\n\\[\\mathbf{a} + t (\\mathbf{b} - \\mathbf{a}) = \\begin{pmatrix} -2 + 9t \\\\ 3 - 3t \\\\ 5 - 6t \\end{pmatrix}.\\]Also, line $CD$ is parameterized by\n\\[\\mathbf{c} + s (\\mathbf{d} - \\mathbf{c}) = \\begin{pmatrix} -3 + 6s \\\\ -2 + 6s \\\\ -5 + 12s \\end{pmatrix}.\\]Thus, we want\n\\begin{align*}\n-2 + 9t &= -3 + 6s, \\\\\n3 - 3t &= -2 + 6s, \\\\\n5 - 6t &= -5 + 12s.\n\\end{align*}Solving this system, we find $t = \\frac{1}{3}$ and $s = \\frac{2}{3}.$  We can find the point of intersection as $\\boxed{(1,2,3)}.$
"""

# S4
import math
import random
import sympy as sp

import numpy as np
class Question():
    def generate_intersecting_lines(self):

        intersection_point = np.random.randint(-20, 20, 3)
        direction_ab = np.random.randint(0, 10, 3)
        direction_cd = np.random.randint(-10, 0, 3)

        t_a = -np.random.randint(-10, 0, 1) 
        t_b = np.random.randint(0, 10, 1)  
        t_c = -np.random.randint(-10, 0, 1)  
        t_d = np.random.randint(0, 10, 1) 

        point_a = intersection_point + t_a * direction_ab
        point_b = intersection_point + t_b * direction_ab
        point_c = intersection_point + t_c * direction_cd
        point_d = intersection_point + t_d * direction_cd

        return point_a, point_b, point_c, point_d, intersection_point

    def initialization(self):
        self.A, self.B, self.C, self.D, self.intersection_point = self.generate_intersecting_lines()

    def solution(self):
        return self.intersection_point

    def generation(self):
        question = f"In coordinate space, $A = ({self.A[0]}, {self.A[1]}, {self.A[2]}),$ $B = ({self.B[0]}, {self.B[1]}, {self.B[2]}),$ $C = ({self.C[0]}, {self.C[1]}, {self.C[2]}),$ and $D = ({self.D[0]}, {self.D[1]}, {self.D[2]}).$  Find the intersection point of lines $AB$ and $CD.$"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())