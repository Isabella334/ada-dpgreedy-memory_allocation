import os

def knapsack_vm(memory, value, capacity):
    n = len(memory)

    # Tabla DP
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Llenado de la tabla
    for i in range(1, n + 1):
        for c in range(capacity + 1):
            if memory[i - 1] > c:
                dp[i][c] = dp[i - 1][c]
            else:
                dp[i][c] = max(
                    dp[i - 1][c],
                    value[i - 1] + dp[i - 1][c - memory[i - 1]]
                )

    selected = []
    c = capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            selected.append(i - 1)
            c -= memory[i - 1]

    selected.reverse()

    return dp[n][capacity], selected


def read_input(file_path):
    with open(file_path, "r") as f:
        lines = f.readlines()

    n, capacity = map(int, lines[0].split())

    memory = []
    value = []

    for line in lines[1:]:
        w, v = map(int, line.split())
        memory.append(w)
        value.append(v)

    return memory, value, capacity


def main():
    base_dir = os.path.dirname(__file__)
    examples_dir = os.path.join(base_dir, "..", "examples")

    test_files = [
        "example_input.txt",
        "case_base.txt",
        "case_no_fit.txt",
        "case_greedy_fail.txt",
        "case_optimal_combo.txt"
    ]

    for file_name in test_files:
        file_path = os.path.join(examples_dir, file_name)

        print(f"\n------ Caso: {file_name} ------")

        try:
            memory, value, capacity = read_input(file_path)
            max_value, selected = knapsack_vm(memory, value, capacity)

            print("Memoria total disponible:", capacity)
            print("Valor máximo alcanzable:", max_value)
            print("Índices de VMs seleccionadas:", selected)

            used_memory = sum(memory[i] for i in selected)
            print("Memoria utilizada:", used_memory)

            print("\nDetalle de selección:")
            for i in selected:
                print(f"VM {i}: memoria={memory[i]}, valor={value[i]}")

        except Exception as e:
            print("Error al procesar el archivo:", e)


if __name__ == "__main__":
    main()