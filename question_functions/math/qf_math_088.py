'''
The equation of a circle which has a center at $(-5,2)$ can be written as $Ax^2 + 2y^2 + Bx + Cy = 40.$ Let $r$ be the radius of the circle. Find $A+B+C+r.$

As the center of the circle is at the point $(-5,2)$ and its radius is $r$, the equation for the circle is $(x+5)^2+(y-2)^2=r^2$. Expanding this, \\begin{align*}\nx^2+10x+25+y^2-4y+4 &= r^2 \\\\\nx^2 + y^2+10x-4y &= r^2-29.\n\\end{align*}Now, this equation must match the form $Ax^2 + 2y^2 + Bx + Cy = 40,$ so we see that we can multiply the above by two so that the coefficients for $y^2$ match: $$2x^2 + 2y^2+20x-8y= 2r^2-58.$$Thus, $A=2$, $B=20$, and $C=-8$. Also, $2r^2-58=40 \\Rightarrow 2r^2=98 \\Rightarrow r^2=49$. As $r$ is the radius, it must be positive, so $r=7$.\nTherefore, $A+B+C+r= 2+20-8+7= \\boxed{21}$.
'''

import random

class Question:

    def initialization(self):
        # Generate small integer values for h and k (center coordinates)
        while True:
            self.h = random.randint(-3, 3)
            self.k = random.randint(-3, 3)
            if self.h != 0 or self.k != 0:
                break  # Ensure that at least one of h or k is non-zero
                   
        self.A = 2  # Coefficient of x^2 in the given circle equation
        self.h_squared_plus_k_squared = self.h**2 + self.k**2

        # Try to find a suitable radius r such that D is a manageable integer
        for _ in range(10): # try 10 times
            self.r = random.randint(2, 5)  # Radius between 2 and 5
            self.D = 2 * self.r**2 - 2 * self.h_squared_plus_k_squared
            if 0 < self.D <= 50:
                break
        else:
            # If no suitable D is found, default to r = 3
            self.r = 3
            self.D = 2 * self.r**2 - 2 * self.h_squared_plus_k_squared

        self.B = -4 * self.h
        self.C = -4 * self.k

    def solution(self):
        h = self.h
        k = self.k
        A = self.A
        B = self.B
        C = self.C
        D = self.D
        r = self.r

        # Start constructing the solution step by step
        solution = f"As the center of the circle is at the point ({h}, {k}) and its radius is {r}, "
        solution += f"the equation for the circle is (x - ({h}))^2 + (y - ({k}))^2 = {r}^2.\n"
        solution += "Expanding this, we get:\n"
        solution += f"x^2 - 2*({h})x + ({h})^2 + y^2 - 2*({k})y + ({k})^2 = {r}^2\n"
        solution += "Simplifying, we have:\n"
        solution += f"x^2 + y^2 - {2*h}x - {2*k}y + {h**2 + k**2} = {r**2}\n"
        solution += f"To match the given equation {A}x^2 + 2y^2 + Bx + Cy = {D}, we multiply both sides by 2:\n"
        solution += f"2x^2 + 2y^2 - {4*h}x - {4*k}y + {2*(h**2 + k**2)} = {2 * r**2}\n"
        solution += "Rewriting, we get:\n"
        solution += f"2x^2 + 2y^2 + ({B})x + ({C})y = {D}\n"
        solution += f"where D = 2 * {r}^2 - 2 * ({h}^2 + {k}^2) = {D}\n"
        solution += f"Therefore, A = {A}, B = {B}, C = {C}, and r = {r}.\n"
        total = A + B + C + r
        solution += f"Thus, A + B + C + r = {A} + ({B}) + ({C}) + {r} = \\boxed{{{total}}}.\n"
        return solution

    def generation(self):
        question = (
            f"The equation of a circle which has a center at $({self.h},{self.k})$ can be written as "
            f"$Ax^2 + 2y^2 + Bx + Cy = {self.D}$. Let $r$ be the radius of the circle. "
            f"Find $A+B+C+r$."
        )
        answer = self.A + self.B + self.C + self.r
        return {"Question": question, "Answer": f"{answer}"}
    
    # 创建对象并生成问题
object = Question()
object.initialization()
print(object.generation())