"""Configuration parameters for RV question generation."""

# Default number of RV questions to generate per question function
NUM_PER_GROUP = 5

# Default random seed for reproducibility
DEFAULT_SEED = 42

# Maximum iterations to try generating a unique question
MAX_ITERATIONS = 100

# Maximum time (seconds) allowed per single question generation attempt
MAX_TIME_PER_QUESTION = 10

# Default output directory for generated data
DEFAULT_OUTPUT_DIR = "./data"

# Source options
SOURCE_ALL = "all"
SOURCE_MATH = "math"
SOURCE_LEETCODE = "leetcode"
