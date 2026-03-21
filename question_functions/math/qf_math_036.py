""" 
The first term of an arithmetic sequence is 1, another term of the sequence is 91 and all of the terms of the sequence are integers. How many distinct arithmetic sequences meet these three conditions?

An arithmetic sequence is formed by adding the common difference to each term to find the next term.  Thus, the common difference must evenly divide the difference $91-1=90$.  Each factor of 90 will correspond to one possible sequence.  For example, the factor 30 corresponds to the sequence $1,31,61,91,...$.  So, we need to count the factors of 90.  Factoring, we find: $$90=2\\cdot 3^2\\cdot 5$$ So, 90 has: $$(1+1)(2+1)(1+1)=12\\text{ factors}$$ This corresponds to $\\boxed{12}$ possible sequences.
"""
import random

class Question():

    def initialization(self):
        self.a1 = random.randint(1, 25)
        self.an = random.randint(50, 100)

    def solution(self):
        possible_sequences = []
        factors = [i for i in range(1, (self.an-self.a1+1)) if (self.an-self.a1) % i == 0]
        
        for d in factors:
            n_minus_1 = (self.an-self.a1) // d
            n = n_minus_1 + 1
            if n > 1:
                possible_sequences.append((n, d))
        
        return possible_sequences

    def generation(self):
        question = f"The first term of an arithmetic sequence is {self.a1}, another term of the sequence is {self.an} and all of the terms of the sequence are integers. How many distinct arithmetic sequences meet these three conditions?"
        possible_sequences = self.solution()
        answer = len(possible_sequences)
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    object = Question()
    object.initialization()
    print(object.generation())