import random

class Question():

    def initialization(self):

        instruction_length = random.randint(3, 8)
        self.instructions = ''.join(random.choices('GLR', k=instruction_length))

    def solution(self):
        x, y, dx, dy = 0, 0, 0, 1
        for i in self.instructions:
            if i == 'R':
                dx, dy = dy, -dx
            elif i == 'L':
                dx, dy = -dy, dx
            elif i == 'G':
                x, y = x + dx, y + dy
        return (x, y) == (0, 0) or (dx, dy) != (0, 1)

    def generation(self):
        question = (
            f"A robot starts at the origin (0, 0) on a 2D plane and faces north. It can be given a sequence of instructions "
            f"where:\n"
            f"- 'G' means go straight one unit.\n"
            f"- 'L' means turn 90 degrees to the left.\n"
            f"- 'R' means turn 90 degrees to the right.\n"
            f"Given the sequence of instructions '{self.instructions}', determine if the robot is bounded in a circle. "
            f"The robot is considered bounded in a circle if it returns to the origin after following the instructions "
            f"indefinitely, or if it ends up facing a different direction than it started. "
            f"Answer True if and only if there exists a circle in the plane such that the robot never leaves the circle, else False."
        )
        answer = self.solution()
        return {"Question": question, "Answer": "True" if answer else "False"}
