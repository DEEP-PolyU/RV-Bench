import random

class Question():

    def initialization(self):
        # Generate random start and finish times within a reasonable range
        self.start_hour = random.randint(0, 23)
        self.start_minute = random.randint(0, 59)
        self.finish_hour = random.randint(0, 23)
        self.finish_minute = random.randint(0, 59)

    def numberOfRounds(self, startTime: str, finishTime: str) -> int:
        sh, sm = startTime.split(":")
        eh, em = finishTime.split(":")
        sh, sm, eh, em = int(sh), int(sm), int(eh), int(em)

        if sh == eh:
            if sm <= em:
                return em // 15 - (sm // 15 + (1 if sm % 15 != 0 else 0))
            else:
                val = 0
                sm = 60 - sm
                val += sm // 15
                val += em // 15
                return 23 * 4 + val
        else:
            if eh < sh:
                eh += 24
            val = 0
            sm = 60 - sm
            val += sm // 15
            val += em // 15
            sh += 1
            return (eh - sh) * 4 + val

    def solution(self):
        startTime = f"{self.start_hour:02d}:{self.start_minute:02d}"
        finishTime = f"{self.finish_hour:02d}:{self.finish_minute:02d}"
        return self.numberOfRounds(startTime, finishTime)

    def generation(self):
        startTime = f"{self.start_hour:02d}:{self.start_minute:02d}"
        finishTime = f"{self.finish_hour:02d}:{self.finish_minute:02d}"
        question = (
            f"You are given the start time {startTime} and the finish time {finishTime}. "
            f"Calculate the number of full 15-minute rounds you have played. "
            f"A full round starts at the beginning of a 15-minute interval (e.g., 00:00, 00:15, 00:30, 00:45). "
            f"Answer the number of full rounds."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
