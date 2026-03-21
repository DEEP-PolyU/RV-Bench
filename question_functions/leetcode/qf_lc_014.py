import random

class Question():

    def initialization(self):
        length = random.randint(2, 5)
        self.s1 = ''.join(random.choices(['x', 'y'], k=length))
        self.s2 = ''.join(random.choices(['x', 'y'], k=length))

    def solution(self):
        s1, s2 = self.s1, self.s2
        x_y, y_x = 0, 0

        for c1, c2 in zip(s1, s2):
            if c1 != c2:
                if c1 == 'x':
                    x_y += 1
                else:
                    y_x += 1

        if (x_y + y_x) % 2 == 1:
            return -1

        swaps = x_y // 2 + y_x // 2
        if x_y % 2 == 1:
            swaps += 2

        return swaps

    def generation(self):
        question = (
            f"Given two strings s1 = '{self.s1}' and s2 = '{self.s2}', consisting of characters 'x' and 'y', "
            "determine the minimum number of swaps needed to make the two strings equal. "
            "If it's not possible, answer -1."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
