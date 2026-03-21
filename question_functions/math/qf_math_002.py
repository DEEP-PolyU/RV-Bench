""" 
A ball is dropped straight down from a height of 16 feet. If it bounces back each time to a height one-half the height from which it last fell, how far will the ball have traveled when it hits the floor for the sixth time, in feet?

The ball first drops 16 feet. It then travels up 8 feet and down 8 feet. When it hits the floor for the sixth time, it will have traveled $16 + 8 + 8 + 4 + 4 + 2 + 2 + 1 + 1 + 1/2 + 1/2 = \\boxed{47}$ feet.
"""

import random

class Question():

    def initialization(self):
        self.initial_height = 2* random.randint(5, 20)
        self.bounces = random.randint(1, 10)

    def solution(self):
        total_distance = 0
        current_height = self.initial_height

        total_distance += current_height

        for _ in range(1, self.bounces):
            current_height /= 2
            total_distance += 2 * current_height

        return total_distance
        

    def generation(self):
        if self.bounces == 1:
            question = f"A ball is dropped straight down from a height of {self.initial_height} feet. If it bounces back each time to a height one-half the height from which it last fell, how far will the ball have traveled when it hits the floor for the {self.bounces}st time, in feet?"
        elif self.bounces  == 2:
            question = f"A ball is dropped straight down from a height of {self.initial_height} feet. If it bounces back each time to a height one-half the height from which it last fell, how far will the ball have traveled when it hits the floor for the {self.bounces}nd time, in feet?"
        elif self.bounces == 3:
            question = f"A ball is dropped straight down from a height of {self.initial_height} feet. If it bounces back each time to a height one-half the height from which it last fell, how far will the ball have traveled when it hits the floor for the {self.bounces}rd time, in feet?"
        else:
            question = f"A ball is dropped straight down from a height of {self.initial_height} feet. If it bounces back each time to a height one-half the height from which it last fell, how far will the ball have traveled when it hits the floor for the {self.bounces}th time, in feet?"

        answer = self.solution()
        if answer % 1 == 0:
            answer = int(answer)
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    object = Question()
    object.initialization()
    print(object.generation())