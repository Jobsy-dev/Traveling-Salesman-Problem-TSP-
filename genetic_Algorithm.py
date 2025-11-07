#Author: Noor Aldin Alsaadi
#Date: 09/11/2024

#Solving Travling Salesman Problem (TSP) with Genetic Algorithim (GA).

import random
import time

class GA:    
    def __init__(self, ex):
        self.distance_matrix = ex['distance_matrix']
        self.population_size = ex['population_size']
        self.generations = ex['generations']
        self.mutation_rate = ex['mutation_rate']
        self.crossover_rate = ex['crossover_rate']
        self.fitness_func = ex['fitness_func']
        self.selection_func = ex['selection_func']
        self.crossover_func = ex['crossover_func']
        self.mutation_func = ex['mutation_func']

    def _generate_population(self):
        population = []
        for _ in range(self.population_size):
            chromosome = []
            for i in range (len(self.distance_matrix)):
                chromosome.append(i)
            random.shuffle(chromosome)
            population.append(chromosome)
        return population

    def solve_TSP(self):
        """
        Solve the TSP using a genetic algorithm.

        This method implements the evolutionary process of a genetic algorithm to find an optimal or near-optimal
        solution to the TSP. It generates an initial population of solutions, evaluates their fitness based on
        the total distance, and evolves the population through selection, crossover, and mutation operations over multiple generations.
        The process continues until the specified number of generations is reached.

        Returns:
            tuple: A tuple containing:
                - cost (float): The total distance.
                - route (list): The best route found.
                - execution_time (float): The time taken to run the genetic algorithm in seconds.
        """
        population = self._generate_population()
        curr_generation = 0
        excution_time = 0
        
        start_time = time.time()
        while curr_generation < self.generations:
            fitness_vals = self.fitness_func(population, self.distance_matrix) #Calculate fitness for the population
            selected_population = self.selection_func(fitness_vals, population) #Select the next generation
            
            if random.random() <= self.crossover_rate:
                parent_1, parent_2 = random.sample(selected_population, 2) #Select two parents for crossover
                child = self.crossover_func(parent_1, parent_2) #Produce a child chromosome from parents
                if random.random() <= self.mutation_rate:
                    child = self.mutation_func(child) #Do a mutation
                selected_population.append(child) #Add child to the population

            population = selected_population

            #Maintain population size by removing the least fit individual
            if len(population) > self.population_size:
                fitness_vals = self.fitness_func(population, self.distance_matrix)
                least_fit_index = fitness_vals.index(min(fitness_vals))
                population.pop(least_fit_index)

            curr_generation += 1 

        #Find best chromosome (solution)
        fitness_vals = self.fitness_func(population, self.distance_matrix)
        most_fit_index = fitness_vals.index(max(fitness_vals))
        best_chromosome_fitness = fitness_vals[most_fit_index]
        best_chromosome = population[most_fit_index]
        
        cost = 1 / best_chromosome_fitness

        route = best_chromosome[:]
        route.append(best_chromosome[0])

        finish_time = time.time()
        excution_time = (finish_time - start_time)
        return cost, route, excution_time