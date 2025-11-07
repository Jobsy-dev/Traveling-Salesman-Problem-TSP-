import random

class Selection:
    """
    Select individuals from the population using roulette wheel selection.

    This method implements the roulette wheel selection technique for a genetic algorithm. 
    Chromosomes are selected based on their fitness values, with higher fitness increasing the probability of selection. 
    Args:
        fitness_values (list): A list of fitness values corresponding to each chromosome in the population.
        population (list): A list of chromosomes in the current generation.
    Returns:
        list: A list of selected chromosomes for the next generation, with the same length as the input population.
    """
    def roulette_wheel(self, fitness_values, population):
        total_fitness = sum(fitness_values)

        #Calc probabilities
        probabilities = []
        for f in fitness_values:
            probabilities.append(f / total_fitness)
        
        # Calc cumulative probabilities
        cumulative_probabilities = []
        cum_sum = 0
        for prob in probabilities:
            cum_sum += prob
            cumulative_probabilities.append(cum_sum)

        selected_chromosomes = []
        while len(selected_chromosomes) < len(population):
            random_num = random.random()
            for i, cum_prob in enumerate(cumulative_probabilities):
                if random_num < cum_prob:
                    selected_chromosomes.append(population[i])
                    break

        return selected_chromosomes

    
    def tournament_selection(self, fitness_values, population, tournament_size=3):
        """
        Select individuals from the population using tournament selection.

        This method implements tournament selection, where a set of chromosomes is chosen 
        randomly from the population, and the chromosome with the highest fitness from the subset is selected for 
        the next generation. This process is repeated until a new population of the same size as the original is formed.

        Args:
            fitness_values (list): A list of fitness values corresponding to each chromosome in the population.
            population (list): A list of chromosomes in the current generation.
            tournament_size (int): The number of individuals competing in each tournament. Default is 3.

        Returns:
            list: A list of selected chromosomes for the next generation.
        """
        selected_chromosomes = []
        
        for _ in range(len(population)):
            tournament_contestants = random.sample(list(enumerate(population)), tournament_size)
            # Find the contestant with the highest fitness
            best_fitness_index = max(tournament_contestants, key=lambda contestant: fitness_values[contestant[0]])[0]
            selected_chromosomes.append(population[best_fitness_index])
        
        return selected_chromosomes