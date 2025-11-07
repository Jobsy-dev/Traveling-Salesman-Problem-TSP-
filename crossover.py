import random

class Crossover:

    def one_point_crossover(self, parent_1, parent_2):
        """
        Perform a one point crossover between two parent chromosomes to create a child chromosome.
        Args:
            parent_1 (list): The first parent chromosome.
            parent_2 (list): The second parent chromosome.
        Returns:
            list: A child chromosome created by combining genes from `parent_1` and `parent_2`.
        """
        chromosome_length = len(parent_1)
        crossover_point = random.randint(1, chromosome_length - 1)

        child = [None] * chromosome_length
        # Copy the segment from parent 1 into the child chromosome up to the crossover point
        for i in range(crossover_point):
            child[i] = parent_1[i]
        
        # Fill in the remaining values from parent 2 while maintaining the order and avoiding duplicates
        for i in range(crossover_point, chromosome_length):
            for j in range(len(parent_2)):
                if parent_2[j] not in child:
                    child[i] = parent_2[j]
                    break

        return child

    def two_points_crossover(self, parent_1, parent_2):
        """
        Perform a two point crossover between two parent chromosomes to create a child chromosome.
        Args:
            parent_1 (list): The first parent chromosome.
            parent_2 (list): The second parent chromosome.
        Returns:
            list: A child chromosome created by combining genes from `parent_1` and `parent_2`.
        """
        chromosome_length = len(parent_1)
        crossover_points = random.sample(range(chromosome_length), 2)
        crossover_points.sort()
        point_1, point_2 = crossover_points

        child = [None] * chromosome_length
        # Copy a segment from parent 1 into the child chromosome
        for i in range(point_1, point_2+1):
            child[i] = parent_1[i]
        
        # Fill in the remaining values from parent 2 while maintaining the order and avoiding duplicates
        for i in range(len(parent_2)):
            if child[i] == None:
                for j in range(len(parent_2)):
                    if parent_2[j] not in child:
                        child[i] = parent_2[j]
                        break
        return child
    
    def PMX():
        pass