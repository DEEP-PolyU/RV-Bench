""" 
If the mean (average) of five consecutive integers is $21,$ what is the smallest of the five integers?

The mean of five consecutive integers is equal to the number in the middle. Since the numbers have a mean of $21,$ if we were to distribute the quantities equally, we would have $21,$ $21,$ $21,$ $21,$ and $21.$ Since the numbers are consecutive, the second number is $1$ less than the $21$ in the middle, while the fourth number is $1$ more than the $21$ in the middle. Similarly, the first number is $2$ less than the $21$ in the middle, while the fifth number is $2$ more than the $21$ in the middle.\n\nThus, the numbers are $21-2,$ $21-1,$ $21,$ $21+1,$ $21+2.$ The smallest of $5$ consecutive integers having a mean of $21,$ is $\\boxed{19}.$
"""

# S3
import math
import random
class Question():
    def initialization(self):
        self.name = random.choice(['three', 'five', 'seven', 'nine', 'eleven'])
        self.name_map = {'three':3, 'five':5, 'seven':7, 'nine':9, 'eleven':11}
        self.mean = random.randint(10, 100)

    def solution(self):
        count = self.name_map[self.name]
        smallest_integer = self.mean - (count - 1) // 2
        return smallest_integer

    def generation(self):
        question = f"If the mean (average) of {self.name} consecutive integers is ${self.mean}$, what is the smallest of the {self.name} integers?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())