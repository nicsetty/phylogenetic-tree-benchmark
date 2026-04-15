from upgma import TreeNode


def compute_r_values(matrix):
    taxa = list(matrix.keys())
    r = {}

    for taxon in taxa:
        total = 0.0
        for other in taxa:
            total += matrix[taxon][other]
        r[taxon] = total

    return r


def compute_q_matrix(matrix):
    taxa = list(matrix.keys())
    n = len(taxa)
    q = {}
    r = compute_r_values(matrix)

    for i in taxa:
        q[i] = {}
        for j in taxa:
            if i == j:
                q[i][j] = 0.0
            else:
                q[i][j] = (n - 2) * matrix[i][j] - r[i] - r[j]

    return q


def print_matrix(matrix, title):
    taxa = list(matrix.keys())

    print(f"\n{title}:")
    print("\t" + "\t".join(taxa))

    for i in taxa:
        row = [i]
        for j in taxa:
            row.append(f"{matrix[i][j]:.2f}")
        print("\t".join(row))


def find_min_q_pair(q_matrix):
    taxa = list(q_matrix.keys())
    min_value = float("inf")
    min_pair = None

    for i in range(len(taxa)):
        for j in range(i + 1, len(taxa)):
            a = taxa[i]
            b = taxa[j]
            if q_matrix[a][b] < min_value:
                min_value = q_matrix[a][b]
                min_pair = (a, b)

    return min_pair, min_value


def neighbor_joining(matrix):
    clusters = {taxon: TreeNode(taxon) for taxon in matrix}
    step = 1

    while len(matrix) > 2:
        print(f"\n--- NJ Step {step} ---")
        print_matrix(matrix, "Current Distance Matrix")

        q_matrix = compute_q_matrix(matrix)
        print_matrix(q_matrix, "Q-Matrix")

        (a, b), min_q = find_min_q_pair(q_matrix)
        print(f"\nJoining: {a} and {b} with Q-value {min_q:.2f}")

        taxa = list(matrix.keys())
        n = len(taxa)
        r = compute_r_values(matrix)

        delta = (r[a] - r[b]) / (n - 2)
        limb_a = 0.5 * (matrix[a][b] + delta)
        limb_b = 0.5 * (matrix[a][b] - delta)

        new_name = f"NJCluster{step}"
        new_node = TreeNode(new_name, left=clusters[a], right=clusters[b], height=0.0)

        clusters[a].height = -limb_a
        clusters[b].height = -limb_b

        remaining = [x for x in matrix if x not in (a, b)]
        new_matrix = {}

        for x in remaining:
            new_matrix[x] = {}
            for y in remaining:
                new_matrix[x][y] = matrix[x][y]

        new_matrix[new_name] = {}
        for x in remaining:
            d_new_x = 0.5 * (matrix[a][x] + matrix[b][x] - matrix[a][b])
            new_matrix[new_name][x] = d_new_x
            new_matrix[x][new_name] = d_new_x

        new_matrix[new_name][new_name] = 0.0

        del clusters[a]
        del clusters[b]
        clusters[new_name] = new_node

        matrix = new_matrix
        step += 1

    taxa = list(matrix.keys())
    a, b = taxa[0], taxa[1]
    final_dist = matrix[a][b]

    root = TreeNode("NJRoot", left=clusters[a], right=clusters[b], height=0.0)
    clusters[a].height = -final_dist / 2.0
    clusters[b].height = -final_dist / 2.0

    return root
