# Solving TSP with GA
This project uses a Genetic Algorithm to solve the Traveling Salesman Problem, where the goal is to find the shortest possible route that visits a set of cities exactly once and returns to the starting city. Various GA parameters are tested to evaluate their impact on solving TSP.

## Prerequisites
Make sure you have Python installed. You can download it from https://www.python.org/downloads/.

Then, install the required Python libraries by running:

    pip install -r requirements.txt

## Running the Code
Step 1: Open the file experiment.py and adjust any necessary parameters.

Remove or modify parameters like population_size, gen_size, mutation_rate, etc., to suit your experiment needs.

Step 2: You can then run the code in two ways:

Option 1: Running all generated experiments (will take a very long time):
1. Open main.py
2. Uncomment 'df = ex.run_all(experiments)'
3. Run code

Option 2: Run a number of experiments:
1. Open main.py
2. Uncomment 'df = ex.run_all(experiments, num_of_ex=1)'
3. Change num_of_ex to the number of experiments you want to run.
4. Run code

The results will be saved in a csv file when all experiments are done.
