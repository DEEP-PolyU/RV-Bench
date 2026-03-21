""" 
Kelly can read five pages of her fiction book or two pages of her history textbook in seven minutes. If Kelly wants to read thirty pages of each book, for how many minutes in total must Kelly read?

Thirty pages of a fiction book is six sets of five pages, so it will take $6\\times 7 = 42$ minutes to read the fiction book. Likewise, thirty pages of a history textbook is fifteen sets of two pages, so it will take $15\\times 7 = 105$ minutes to read the history textbook. In total, this will be $42+105 = \\boxed{147}$ minutes.
"""

import random 

# S3
class Question:     
    def initialization(self):
        
        self.pages_of_class1 = random.randint(5, 20)
        self.pages_of_class2 = random.randint(2, 10)
        self.minutes_per_session = random.randint(1, 20)
        self.total_pages_class1 = random.randint(20, 100)
        self.total_pages_class2 = random.randint(20, 100)

    def solution(self):
        time_per_page_class1 = self.minutes_per_session / self.pages_of_class1
        time_per_page_class2 = self.minutes_per_session / self.pages_of_class2
        
        total_time_class1 = self.total_pages_class1 * time_per_page_class1
        total_time_class2 = self.total_pages_class2 * time_per_page_class2
        total_time = (total_time_class1 + total_time_class2)
        total_time1 = total_time + 1e-10
        total_time2 = total_time - 1e-10
        return "{:.1f}".format(total_time1) + "; " + "{:.1f}".format(total_time2)

    def generation(self):
        
        question = f"Someone can read {self.pages_of_class1} pages of Class1 book or {self.pages_of_class2} pages of Class2 textbook in {self.minutes_per_session} minutes. " \
                   f"If This person wants to read {self.total_pages_class1} pages of Class1 book and read {self.total_pages_class2} pages of Class2 textbook, for how many minutes in total must this person read? Only final answer should be rounded to one decimal places but intermediate results should not."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())

