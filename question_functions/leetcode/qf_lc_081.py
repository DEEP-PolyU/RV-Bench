import random

class Question():

    def initialization(self):
        # Generate random dimensions and mass within reasonable constraints
        self.length = random.randint(1, 10000)
        self.width = random.randint(1, 10000)
        self.height = random.randint(1, 10000)
        self.mass = random.randint(1, 200)  # Mass can be up to 200 to keep it manageable

    def solution(self):
        # Determine if the box is bulky
        bulky = (self.length >= 10000 or self.width >= 10000 or self.height >= 10000 or
                 self.length * self.width * self.height >= 10 ** 9)

        # Determine if the box is heavy
        heavy = (self.mass >= 100)

        # Categorize the box based on bulky and heavy conditions
        if bulky and heavy:
            return "Both"
        elif bulky:
            return "Bulky"
        elif heavy:
            return "Heavy"
        else:
            return "Neither"

    def generation(self):
        question = (
            f"A box has a length of {self.length} units, a width of {self.width} units, a height of {self.height} units, "
            f"and a mass of {self.mass} kilograms. Categorize the box based on the following criteria:\n"
            f"- If the box's volume is greater than or equal to 10^9 cubic units or any of its dimensions are greater than or equal to 10,000 units, it is 'Bulky'.\n"
            f"- If the mass of the box is greater than or equal to 100 kilograms, it is 'Heavy'.\n"
            f"- If the box is both 'Bulky' and 'Heavy', it is categorized as 'Both'.\n"
            f"- If the box is neither 'Bulky' nor 'Heavy', it is categorized as 'Neither'.\n"
            f"What is the category of the box?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": answer}
