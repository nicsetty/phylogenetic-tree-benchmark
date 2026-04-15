class TreeNode:
    def __init__(self, name, left=None, right=None, height=0.0):
        self.name = name
        self.left = left
        self.right = right
        self.height = height

    def is_leaf(self):
        return self.left is None and self.right is None

    def to_newick(self, parent_height=None):
        if self.is_leaf():
            if parent_height is None:
                return self.name
            branch_length = abs(parent_height - self.height)
            return f"{self.name}:{branch_length:.2f}"

        left_str = self.left.to_newick(self.height)
        right_str = self.right.to_newick(self.height)

        if parent_height is None:
            return f"({left_str},{right_str}){self.name};"

        branch_length = abs(parent_height - self.height)
        return f"({left_str},{right_str}){self.name}:{branch_length:.2f}"


def find_min_pair(matrix):
    taxa = list(matrix.keys())
    min_distance = float("inf")
    min_pair = None

    for i in range(len(taxa)):
        for j in range(i + 1, len(taxa)):
            a = taxa[i]
            b = taxa[j]
            if matrix[a][b] < min_distance:
                min_distance = matrix[a][b]
                min_pair = (a, b)

    return min_pair, min_distance


def upgma(matrix, print_matrix_fn):
    clusters = {}
    cluster_sizes = {}

    for taxon in matrix:
        clusters[taxon] = TreeNode(taxon)
        cluster_sizes[taxon] = 1

    step = 1

    while len(matrix) > 1:
        print(f"\n--- UPGMA Step {step} ---")
        print_matrix_fn(matrix, title="Current Matrix")

        (a, b), min_dist = find_min_pair(matrix)
        print(f"\nMerging: {a} and {b} with distance {min_dist:.2f}")

        size_a = cluster_sizes[a]
        size_b = cluster_sizes[b]

        new_cluster_name = f"Cluster{step}"
        new_height = min_dist / 2.0
        new_node = TreeNode(
            new_cluster_name,
            left=clusters[a],
            right=clusters[b],
            height=new_height
        )

        remaining = [x for x in matrix if x not in (a, b)]
        new_matrix = {}

        for x in remaining:
            new_matrix[x] = {}
            for y in remaining:
                new_matrix[x][y] = matrix[x][y]

        new_matrix[new_cluster_name] = {}
        for x in remaining:
            dist_to_new = (
                size_a * matrix[a][x] + size_b * matrix[b][x]
            ) / (size_a + size_b)

            new_matrix[new_cluster_name][x] = dist_to_new
            new_matrix[x][new_cluster_name] = dist_to_new

        new_matrix[new_cluster_name][new_cluster_name] = 0.0

        del clusters[a]
        del clusters[b]
        del cluster_sizes[a]
        del cluster_sizes[b]

        clusters[new_cluster_name] = new_node
        cluster_sizes[new_cluster_name] = size_a + size_b

        matrix = new_matrix
        step += 1

    root_name = list(clusters.keys())[0]
    return clusters[root_name]
