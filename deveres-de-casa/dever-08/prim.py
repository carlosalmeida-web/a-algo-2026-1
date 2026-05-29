"""Implementação do Algoritmo de Prim.

Objetivo:
Conectar os polos tecnológicos A, B, C, D, E e F com a menor
quantidade possível de quilômetros de cabo de fibra óptica.
"""


class Graph:
    """Representa um grafo não direcionado e ponderado."""

    def __init__(self):
        """Inicializa o grafo vazio."""
        self.adjacency_list = {}

    def add_edge(self, origin, destination, distance):
        """Adiciona uma aresta entre dois polos tecnológicos."""
        self.adjacency_list.setdefault(origin, [])
        self.adjacency_list.setdefault(destination, [])

        self.adjacency_list[origin].append((destination, distance))
        self.adjacency_list[destination].append((origin, distance))

    def prim(self, start):
        """Executa o Algoritmo de Prim a partir de um polo inicial."""
        visited = {start}
        selected_edges = []
        total_distance = 0

        while len(visited) < len(self.adjacency_list):
            smallest_edge = None

            for city in visited:
                for neighbor, distance in self.adjacency_list[city]:
                    if neighbor not in visited:
                        if (
                            smallest_edge is None
                            or distance < smallest_edge[2]
                        ):
                            smallest_edge = (city, neighbor, distance)

            origin, destination, distance = smallest_edge
            visited.add(destination)
            selected_edges.append(smallest_edge)
            total_distance += distance

        return selected_edges, total_distance


def main():
    """Executa o programa principal."""
    graph = Graph()

    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 4)
    graph.add_edge("B", "C", 2)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 5)
    graph.add_edge("C", "E", 6)
    graph.add_edge("D", "E", 3)
    graph.add_edge("D", "F", 4)
    graph.add_edge("E", "F", 2)

    selected_edges, total_distance = graph.prim("A")

    print("ROTAS DOS CABOS A SEREM INSTALADOS:")
    for origin, destination, distance in selected_edges:
        print(f"{origin} -> {destination}: {distance} km")

    print(f"\nQuantidade total mínima de cabos: {total_distance} km")


if __name__ == "__main__":
    main()