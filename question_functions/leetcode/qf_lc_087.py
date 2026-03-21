import random

class Question():

    def initialization(self):
        # Randomly generate the arrival time and delay time
        self.arrival_time = random.randint(0, 23)  # Valid arrival times are between 0 and 23
        self.delay_time = random.randint(1, 12)   # Delay times are kept reasonable (1 to 12 hours)

    def solution(self):
        # Calculate the delayed arrival time
        delayed_time = self.arrival_time + self.delay_time
        if delayed_time >= 24:
            delayed_time -= 24
        return delayed_time

    def generation(self):
        # Generate the problem statement
        question = (
            f"A train is scheduled to arrive at {self.arrival_time}:00 hours. "
            f"However, due to a delay of {self.delay_time} hours, calculate the updated arrival time (in 24-hour format)."
        )
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}:00"}
