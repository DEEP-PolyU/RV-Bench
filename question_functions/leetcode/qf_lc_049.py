import random
from math import isqrt

class Question():

    def initialization(self):
        # Initialize memory1 and memory2 with random values within a reasonable range
        self.memory1 = random.randint(2, 10)
        self.memory2 = random.randint(2, 10)

    def solve_quadratic(self, a, b):
        # Helper function to solve quadratic equation x^2 + a*x - b = 0
        discriminant = a * a + 4 * b
        return (-a + isqrt(discriminant)) // 2

    def solution(self):
        memory1, memory2 = self.memory1, self.memory2
        inverted = False
        if memory2 > memory1:
            memory2, memory1 = memory1, memory2
            inverted = True

        # Compute the number of steps in the first stage
        i_start = self.solve_quadratic(1, 2 * (memory1 - memory2))

        memory1 -= i_start * (i_start + 1) // 2

        if memory1 == memory2:
            inverted = False

        n_end = self.solve_quadratic((i_start + 1), memory2)

        i_end_1 = i_start - 1 + 2 * n_end
        i_end_2 = i_start + 2 * n_end

        sum1 = n_end * (i_start + 1 + i_end_1) // 2
        sum2 = n_end * (i_start + 2 + i_end_2) // 2

        memory1 -= sum1
        memory2 -= sum2

        full_cnt = 2 * n_end + i_start

        if memory1 >= i_end_2 + 1:
            memory1 -= (i_end_2 + 1)
            full_cnt += 1

        if inverted:
            return [full_cnt + 1, memory2, memory1]
        else:
            return [full_cnt + 1, memory1, memory2]

    def generation(self):
        self.initialization()
        question = f"You are given two integers, memory1 = {self.memory1} and memory2 = {self.memory2}. " \
                   f"Every second, a memory leak occurs, and the memory with more available memory loses 1, 2, 3, ... units of memory " \
                   f"sequentially until both memories are less than the current second's required memory. " \
                   f"Answer the number of seconds needed for the memory leak to stop and the remaining memory in each memory unit."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])