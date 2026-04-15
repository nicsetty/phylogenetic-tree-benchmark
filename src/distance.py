def hamming_distance(seq1, seq2):
    if len(seq1) != len(seq2):
        raise ValueError("Sequences must be the same length.")

    mismatches = 0
    for a, b in zip(seq1, seq2):
        if a != b:
            mismatches += 1

    return mismatches


def compute_distance_matrix(sequences):
    taxa = list(sequences.keys())
    matrix = {}

    for taxon1 in taxa:
        matrix[taxon1] = {}
        for taxon2 in taxa:
            distance = hamming_distance(sequences[taxon1], sequences[taxon2])
            matrix[taxon1][taxon2] = distance

    return matrix


def print_distance_matrix(matrix, title="Distance Matrix"):
    taxa = list(matrix.keys())

    print(f"\n{title}:")
    print("\t" + "\t".join(taxa))

    for taxon1 in taxa:
        row = [taxon1]
        for taxon2 in taxa:
            row.append(f"{matrix[taxon1][taxon2]:.2f}")
        print("\t".join(row))
