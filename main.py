from experiment import *
ex = Experiment()
experiments = ex.generate_experiments()
# df = ex.run(experiments)
# df = ex.run(experiments, num_of_ex=1)

df.to_csv('experiment_results_test.csv', index=False)
