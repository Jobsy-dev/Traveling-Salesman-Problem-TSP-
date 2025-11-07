import random

class Mutation:
    """
    Simple mutation by swapping two random elements in the given list.
    Args:
        child  (list): A list of elements (cities in a tour).
    Returns:
        list: The mutated list with two elements swapped.
    """
    def swap(self, child):
        swap_points = random.sample(range(len(child)), 2)
        index_1, index_2 = swap_points
        # Swap two cities
        child[index_1], child[index_2] = child[index_2], child[index_1]
        return child