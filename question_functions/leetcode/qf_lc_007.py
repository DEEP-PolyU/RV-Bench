import random
import math

class Question():

    def initialization(self):
        self.label = random.randint(10, 30)

    def solution(self):
        label = self.label
        res = []
        level = int(math.log2(label)) + 1

        while label != 0:
            res.append(label)
            level_max = 2**level - 1
            level_min = 2**(level - 1)
            label = (level_max + level_min - label) // 2
            level -= 1

        return res[::-1]

    def generation(self):
        question = (
            f"Consider a binary tree with a zigzag labeling. In this tree, the root is labeled 1, "
            f"the second level is labeled from right to left as [3, 2], the third level from left to right as [4, 5, 6, 7], and so on. "
            f"Given the label {self.label}, find the path from the root to this label."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
