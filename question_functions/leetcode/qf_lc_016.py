import random


class Question():

    def initialization(self):

        self.cheese = random.randint(1, 20)
        self.tomato = random.randint(2 * self.cheese,
                                     4 * self.cheese)

    def solution(self):
        # Implementing the solution logic
        tomato = self.tomato
        cheese = self.cheese

        if tomato < cheese:
            return []

        jumbo = (tomato - (2 * cheese)) // 2
        small = cheese - jumbo

        tomato -= 4 * jumbo + 2 * small
        cheese -= jumbo + small

        if tomato == 0 and cheese == 0 and jumbo >= 0 and small >= 0:
            return [jumbo, small]

        return []

    def generation(self):
        question = (f"Given {self.tomato} tomatoes and {self.cheese} cheeses, how many jumbo burgers and small burgers "
                    f"can be made without any leftover ingredients? Jumbo Burger: 4 tomato slices and 1 cheese slice. "
                    f"Small Burger: 2 Tomato slices and 1 cheese slice. Answer [jumbo_burgers, small_burgers] so that the "
                    f"number of remaining tomatoes equal to 0 and the number of remaining cheeses equal to 0. "
                    f"If it is not possible to make the remaining tomatoes and cheeses equal to 0, answer [].")
        answer = self.solution()

        if not answer:
            return {"Question": question, "Answer": "[]"}
        else:
            jumbo_burgers, small_burgers = answer
            return {"Question": question, "Answer": f"[{jumbo_burgers}, {small_burgers}]"}
