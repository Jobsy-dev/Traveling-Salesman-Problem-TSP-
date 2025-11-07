import numpy as np
import tsplib95

class Data:
    def get_distance(self, distance_matrix, city_from, city_to):
        return distance_matrix[city_from][city_to]
    
    def load_matrix(self, filename):
        m = np.loadtxt(f'Distance_Matrices/{filename}')
        return m

    def convert_tsp_file_to_matrix(self, filename):
        """
        Convert a TSP file into a distance matrix and save it as a text file.
        Args:
            filename (str): The name of the TSP file (without the `.tsp` extension).
        """
        problem = tsplib95.load(f'TSP_Coordinates/TSP/{filename}.tsp')
        graph = problem.get_graph()
        n = len(graph.nodes)
        distance_matrix = np.zeros((n, n))
        for i, node_i in enumerate(graph.nodes):
            for j, node_j in enumerate(graph.nodes):
                if i != j:
                    distance_matrix[i, j] = problem.get_weight(node_i, node_j)
        np.savetxt(f'Distance_Matrices/{filename}.txt', distance_matrix, fmt='%d')


da = Data()
da.convert_tsp_file_to_matrix('d493')
