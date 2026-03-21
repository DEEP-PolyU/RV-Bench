import random

class Question():

    def initialization(self):
        # Generate random dates for Alice and Bob within a reasonable range
        self.arriveAlice = self.generateRandomDate()
        self.leaveAlice = self.generateRandomDate()
        self.arriveBob = self.generateRandomDate()
        self.leaveBob = self.generateRandomDate()

        # Ensure that leave dates are after arrive dates
        if self.leaveAlice < self.arriveAlice:
            self.arriveAlice, self.leaveAlice = self.leaveAlice, self.arriveAlice
        if self.leaveBob < self.arriveBob:
            self.arriveBob, self.leaveBob = self.leaveBob, self.arriveBob

    def generateRandomDate(self):
        # Generate a random month (1-12) and day (1-31)
        month = random.randint(1, 12)
        day = random.randint(1, 31)
        # Handle months with fewer than 31 days
        if month in {4, 6, 9, 11} and day > 30:
            day = 30
        elif month == 2 and day > 28:
            day = 28
        return f"{month:02d}-{day:02d}"

    def getDate(self, date):
        # Convert a date string (MM-DD) to the number of days since the start of the year
        monthList = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        month = int(date[:2])
        days = int(date[3:])
        return sum(monthList[: month - 1]) + days

    def solution(self):
        # Calculate the overlap in days
        overlapStart = max(self.getDate(self.arriveAlice), self.getDate(self.arriveBob))
        overlapEnd = min(self.getDate(self.leaveAlice), self.getDate(self.leaveBob))
        overlapDays = max(0, overlapEnd - overlapStart + 1)
        return overlapDays

    def generation(self):
        question = (
            f"Alice and Bob are traveling to a city. Alice arrives on {self.arriveAlice} and leaves on {self.leaveAlice}. "
            f"Bob arrives on {self.arriveBob} and leaves on {self.leaveBob}. "
            f"How many days do Alice and Bob spend together in the city?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
