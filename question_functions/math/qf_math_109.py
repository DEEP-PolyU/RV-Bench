""" 
If $x$ is the average of $13$, $-16$, and $6$ and if $y$ is the cube root of $8$, find $x^2 + y^3$.

We first find the $x$, the average of $13$, $-16$, and $6$ by summing the three integers and dividing the sum by $3$, so we have that $x = \\frac{13+(-16)+6}{3}=\\frac{3}{3}=1$. Now, we try to find $y$, the cube root of $8$. We know that $2^3=8$, so $y=\\sqrt[3]{8}=2$. Finally, we can substitute in $1$ for $x$ and $2$ for $y$ to find $x^2+y^3$: $$x^2+y^3=(1)^2+(2)^3 = 1 + 8 = \\boxed{9}.$$
"""

# S3
import math
import random
class Question():
    def initialization(self):
        self.numbers = [random.randint(-20, 20) for _ in range(3)]
        self.cube_root_num = random.randint(1, 1000)

    def solution(self):
        x = sum(self.numbers) / len(self.numbers)
        result = x**2 + self.cube_root_num
        result1 = result + 1e-10
        result2 = result - 1e-10
        return "{:.2f}".format(result1) + "; " + "{:.2f}".format(result2)

    def generation(self):
        question = f"If $x$ is the average of ${self.numbers[0]}$, ${self.numbers[1]}$, and ${self.numbers[2]}$ and if $y$ is the cube root of ${self.cube_root_num}$, find $x^2 + y^3$. Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())