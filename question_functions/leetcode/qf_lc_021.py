import random

class Question():

    def initialization(self):

        self.hour = random.randint(1, 12)
        self.minutes = random.randint(0, 59)

    def solution(self):

        hour_angle = (self.hour % 12) * 30 + (self.minutes / 60) * 30
        minute_angle = self.minutes * 6
        angle = abs(minute_angle - hour_angle)
        if angle > 180:
            angle = 360 - angle
        return round(angle, 2)

    def generation(self):

        question = (f"Given a clock showing {self.hour} hour(s) and {self.minutes} minute(s), calculate the smaller angle"
                    f" (in degrees, e.g. 90^\\circ) between the hour and minute hands.")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer) +"^\\circ"}
