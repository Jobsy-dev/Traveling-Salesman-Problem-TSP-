from data import *

class Fitness:
    def __init__(self):
        self.data = Data()

    def evaluate(self, population, distance_matrix):
        """
        Evaluate the fitness of a population of chromosomes based on the total distance traveled.

        This method calculates the fitness of each chromosome in the population.
        The fitness is inversely proportional to the total distance of the route represented by the chromosome.
        Shorter routes result in higher fitness values.

        Args:
            population (list): A list of chromosomes, where each chromosome represents a route through the cities.
            distance_matrix (np.array): A 2D numpy array representing the distances between cities.

        Returns:
            list: A list of fitness values for the population, where each fitness value is the inverse of the total 
                distance for the corresponding chromosome.
        """
        fitness_values = []
    
        for i in range(len(population)):
            distance_tot = 0

            #Calc total distance for each chromosom
            for j in range(len(distance_matrix)-1):
                distance = self.data.get_distance(distance_matrix, population[i][j], population[i][j+1])
                distance_tot += distance

            #Add return to origin distance
            distance_tot += self.data.get_distance(distance_matrix, population[i][-1], population[i][0])

            #Inverse value so higher value equal better fitness
            fitness_values.append(1/distance_tot)

        return fitness_values