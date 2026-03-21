import random

class Question():

    def initialization(self):
        # Generate a random Celsius temperature within a reasonable range
        self.celsius = round(random.uniform(-100.0, 100.0), 2)  # Temperature range: -100.0°C to 100.0°C

    def solution(self):
        kelvin = self.celsius + 273.15
        fahrenheit = self.celsius * 1.80 + 32.00
        return [round(kelvin, 2), round(fahrenheit, 2)]

    def generation(self):
        question = (
            f"Given a temperature of {self.celsius}°C, convert it to Kelvin and Fahrenheit. "
            f"Provide the results as a list [Kelvin, Fahrenheit], rounded to two decimal places."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
