import random

class Question():

    def initialization(self):
        # Randomly generate variables within specified ranges
        self.fuel_available = random.randint(1, 15)  # `a` must be between 1 and 15
        self.additional_tank = random.randint(0, 15)  # `b` must be between 0 and 15

    def solution(self):
        # Calculate the total distance traveled based on the provided formula
        a = self.fuel_available
        b = self.additional_tank
        return (a + min((a - 1) // 4, b)) * 10

    def generation(self):
        # Construct the problem statement and provide the answer
        question = (
            f"A vehicle starts with {self.fuel_available} units of fuel and has access to "
            f"{self.additional_tank} additional fuel tanks. Each additional tank can be used "
            f"to extend the range by 10 units. The vehicle consumes 1 unit of fuel every 10 units "
            f"of distance traveled, and for every 4 units of initial fuel, it can use one additional tank. "
            f"What is the total distance the vehicle can travel?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
