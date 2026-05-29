class MaxHeap:

    def __init__(self):
        self.heap = []

    def insert(self, value):
        """Insere um valor na heap e reorganiza a estrutura."""
        print(f"\nInserindo o elemento: {value}")
        self.heap.append(value)
        self._heapify_up(len(self.heap) - 1)
        self.show_tree()

    def remove_max(self):
        """Remove o maior elemento da heap e reorganiza a estrutura."""
        if not self.heap:
            print("\nHeap vazia. Não há elementos para remover.")
            return None

        max_value = self.heap[0]
        print(f"\nRemovendo o elemento de maior prioridade: {max_value}")

        last_value = self.heap.pop()

        if self.heap:
            self.heap[0] = last_value
            self._heapify_down(0)

        self.show_tree()
        return max_value

    def _heapify_up(self, index):
        """Reorganiza a heap de baixo para cima após uma inserção."""
        while index > 0:
            parent_index = (index - 1) // 2
            parent_value = self.heap[parent_index]
            child_value = self.heap[index]

            print(
                f"Comparando pai {parent_value} "
                f"com filho {child_value}"
            )

            if child_value > parent_value:
                print(f"Trocando {child_value} com {parent_value}")
                self.heap[index], self.heap[parent_index] = (
                    self.heap[parent_index],
                    self.heap[index],
                )
                index = parent_index
            else:
                print("Nenhuma troca necessária.")
                break

    def _heapify_down(self, index):
        """Reorganiza a heap de cima para baixo após uma remoção."""
        size = len(self.heap)

        while True:
            left_child_index = 2 * index + 1
            right_child_index = 2 * index + 2
            largest_index = index

            if left_child_index < size:
                print(
                    f"Comparando pai {self.heap[index]} "
                    f"com filho esquerdo {self.heap[left_child_index]}"
                )
                if self.heap[left_child_index] > self.heap[largest_index]:
                    largest_index = left_child_index

            if right_child_index < size:
                print(
                    f"Comparando pai {self.heap[index]} "
                    f"com filho direito {self.heap[right_child_index]}"
                )
                if self.heap[right_child_index] > self.heap[largest_index]:
                    largest_index = right_child_index

            if largest_index != index:
                print(
                    f"Trocando {self.heap[index]} "
                    f"com {self.heap[largest_index]}"
                )
                self.heap[index], self.heap[largest_index] = (
                    self.heap[largest_index],
                    self.heap[index],
                )
                index = largest_index
            else:
                print("Heap reorganizada. Nenhuma troca adicional necessária.")
                break

    def show_tree(self):
        """Mostra a heap como lista e como árvore."""
        print(f"Heap atual em lista: {self.heap}")
        print("Estrutura da árvore:")

        level = 0
        index = 0

        while index < len(self.heap):
            elements_in_level = 2**level
            level_values = self.heap[index:index + elements_in_level]
            print(" ".join(str(value) for value in level_values))
            index += elements_in_level
            level += 1


def main():
    """Executa a demonstração completa da Heap Máxima."""
    values = [13, 2, 6, 25, 8, 40, 1]
    max_heap = MaxHeap()

    print("PROCESSO DE INSERÇÃO NA HEAP MÁXIMA")
    print(f"Lista inicial: {values}")

    for value in values:
        max_heap.insert(value)

    print("\nPROCESSO DE REMOÇÃO DA HEAP MÁXIMA")

    while max_heap.heap:
        max_heap.remove_max()


if __name__ == "__main__":
    main()