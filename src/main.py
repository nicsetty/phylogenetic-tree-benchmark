from fasta_utils import read_fasta
from distance import compute_distance_matrix, print_distance_matrix
from upgma import upgma
from neighbor_joining import neighbor_joining
from benchmark import benchmark_algorithm
import os


def save_to_file(filename, content):
    os.makedirs("results", exist_ok=True)
    with open(f"results/{filename}", "w") as f:
        f.write(content)


def matrix_to_string(matrix, title="Distance Matrix"):
    taxa = list(matrix.keys())
    output = [f"{title}:"]
    output.append("\t" + "\t".join(taxa))

    for t1 in taxa:
        row = [t1]
        for t2 in taxa:
            row.append(f"{matrix[t1][t2]:.2f}")
        output.append("\t".join(row))

    return "\n".join(output) + "\n"


def main():
    file_path = "data/real.fasta"

    sequences = read_fasta(file_path)

    print("Sequences read from FASTA:\n")
    sequence_output = []
    for name, seq in sequences.items():
        line = f"{name} : {seq}"
        print(line)
        sequence_output.append(line)

    matrix = compute_distance_matrix(sequences)
    print_distance_matrix(matrix)

    save_to_file("sequences.txt", "\n".join(sequence_output) + "\n")
    save_to_file("distance_matrix.txt", matrix_to_string(matrix))

    print("\n================ UPGMA ================")
    upgma_tree, upgma_runtime, upgma_memory = benchmark_algorithm(
        upgma,
        compute_distance_matrix(sequences),
        print_distance_matrix
    )

    upgma_tree_str = upgma_tree.to_newick()
    print("\nFinal UPGMA tree in Newick format:")
    print(upgma_tree_str)
    print(f"UPGMA Runtime: {upgma_runtime:.6f} seconds")
    print(f"UPGMA Peak Memory: {upgma_memory:.2f} KB")

    save_to_file("upgma_tree.txt", upgma_tree_str + "\n")

    print("\n================ Neighbor Joining ================")
    nj_tree, nj_runtime, nj_memory = benchmark_algorithm(
        neighbor_joining,
        compute_distance_matrix(sequences)
    )

    nj_tree_str = nj_tree.to_newick()
    print("\nFinal Neighbor-Joining tree in Newick format:")
    print(nj_tree_str)
    print(f"NJ Runtime: {nj_runtime:.6f} seconds")
    print(f"NJ Peak Memory: {nj_memory:.2f} KB")

    save_to_file("nj_tree.txt", nj_tree_str + "\n")

    benchmark_output = []
    benchmark_output.append("Benchmark Results")
    benchmark_output.append("=================")
    benchmark_output.append(f"UPGMA Runtime: {upgma_runtime:.6f} seconds")
    benchmark_output.append(f"UPGMA Peak Memory: {upgma_memory:.2f} KB")
    benchmark_output.append(f"NJ Runtime: {nj_runtime:.6f} seconds")
    benchmark_output.append(f"NJ Peak Memory: {nj_memory:.2f} KB")

    save_to_file("benchmark.txt", "\n".join(benchmark_output) + "\n")


if __name__ == "__main__":
    main()
