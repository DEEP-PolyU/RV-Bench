import random
import math

class Question():

    def initialization(self):
        # Randomly generate the size of the list and its elements
        self.num_elements = random.randint(3, 5)
        self.elements = [random.randint(10, 50) for _ in range(self.num_elements)]

    def solution(self):
        total_sum = 0

        for number in self.elements:
            number_of_divisors = 2
            res = 1 + number


            for j in range(2, int(math.sqrt(number)) + 1):
                if number % j == 0:
                    if j == number // j:
                        number_of_divisors += 1
                        res += j
                    else:
                        number_of_divisors += 2
                        res += j + (number // j)

                if number_of_divisors > 4:
                    break

            if number_of_divisors == 4:
                total_sum += res

        return total_sum

    def generation(self):
        question = (f"Given a list of numbers: {self.elements}, calculate the sum of all divisors of numbers in the list"
                    f" that have exactly four divisors.")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

