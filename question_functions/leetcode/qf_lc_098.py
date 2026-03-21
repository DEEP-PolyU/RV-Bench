import random

class Question():

    def initialization(self):
        # Randomize the number of children and ensure constraints
        self.num_children = 3  # Fixed number of children
        self.candy_limit = random.randint(1, 5)
        self.total_candies = random.randint(
            1, self.num_children * self.candy_limit
        )  # Ensure total_candies is within a valid range

    def solution(self):
        # Recursive function to calculate the number of ways to distribute candies
        def ways_to_distribute_candies(remaining_candies, candy_limit, remaining_children):
            # Base case: no candies left, valid distribution
            if remaining_candies == 0:
                return 1
            # Base case: no children left or limit exceeded, invalid distribution
            if remaining_children == 0 or candy_limit == 0:
                return 0

            ways = 0
            # Try distributing candies to the current child within the limit
            for i in range(min(candy_limit, remaining_candies) + 1):
                ways += ways_to_distribute_candies(
                    remaining_candies - i, candy_limit, remaining_children - 1
                )
            return ways

        # Call the recursive function
        return ways_to_distribute_candies(self.total_candies, self.candy_limit, self.num_children)

    def generation(self):
        # Generate the question content
        question = (
            f"Suppose there are {self.total_candies} candies and {self.num_children} children. "
            f"Each child can receive up to {self.candy_limit} candies. "
            f"How many ways can you distribute the candies among the children?"
        )
        # Calculate the solution
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data)