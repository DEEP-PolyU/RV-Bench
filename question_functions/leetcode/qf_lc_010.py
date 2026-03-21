import random
import calendar

class Question():

    def initialization(self):

        self.year = random.randint(2000, 2100)
        self.month = random.randint(1, 12)
        self.day = random.randint(1, calendar.monthrange(self.year, self.month)[1])

    def solution(self):
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        weekday = calendar.weekday(self.year, self.month, self.day)
        return days[weekday]

    def generation(self):
        question = (
            f"Given the date {self.year}-{self.month:02d}-{self.day:02d} "
            f"in the format YYYY-MM-DD, determine the day of the week. "
            "The output should be one of ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']."
        )
        answer = self.solution()
        return {"Question": question, "Answer": answer}
