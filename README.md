# Phylogenetic Tree Reconstruction and Algorithm Benchmarking

## Overview

This project focuses on reconstructing phylogenetic trees from biological sequence data and benchmarking classical algorithms used in computational molecular biology.

A phylogenetic tree represents the evolutionary relationships between organisms or genetic sequences based on similarities and differences in their DNA. In this project, two widely used distance-based phylogenetic reconstruction algorithms are implemented and compared:

- UPGMA (Unweighted Pair Group Method with Arithmetic Mean)
- Neighbor Joining (NJ)

The goal of the project is to understand how different algorithmic assumptions affect tree structure, branch lengths, and performance.

---

## Problem Statement

Given a set of DNA sequences, the objective is to:

- infer evolutionary relationships between sequences,
- construct phylogenetic trees from the sequence data,
- and compare different algorithms used for this reconstruction.

Different phylogenetic algorithms may produce different trees because they rely on different assumptions, optimization principles, and computational strategies.

---

## Why This Project Matters

Phylogenetic tree reconstruction is an important problem in bioinformatics because it helps researchers:

- study evolutionary relationships between species,
- track mutation patterns in viral genomes,
- analyze bacterial outbreaks,
- and compare biological sequences computationally.

This type of analysis is especially useful in real-world applications such as studying SARS-CoV-2 evolution, epidemiology, and comparative genomics.

---

## Algorithms Implemented

### 1. UPGMA

UPGMA is a hierarchical clustering algorithm that constructs a phylogenetic tree by repeatedly merging the closest pair of sequences or clusters.

**Key characteristics:**
- distance-based method,
- simple and efficient,
- assumes a constant rate of evolution (molecular clock),
- produces symmetric trees.

### 2. Neighbor Joining

Neighbor Joining is also a distance-based phylogenetic reconstruction method, but it is more flexible than UPGMA.

**Key characteristics:**
- uses a Q-matrix to choose the best pair to join,
- does not assume equal rates of evolution,
- often produces more realistic branch lengths,
- widely used for real biological data.

---

## How the Project Works

The workflow of the project is:

1. Read DNA sequences from a FASTA file  
2. Store and process sequences  
3. Compute pairwise Hamming distances  
4. Build a distance matrix  
5. Construct a phylogenetic tree using UPGMA  
6. Construct a phylogenetic tree using Neighbor Joining  
7. Benchmark runtime and memory usage  
8. Save outputs to the `results/` folder  

---

## Input Data

The program expects DNA sequences in **FASTA format**.

Example:

```fasta
>Sequence1
ATGCTAGC
>Sequence2
ATGCTTGC
```
For this project, real genomic sequence data were used in a cleaned FASTA format with equal-length sequences.

---
## Distance Metric Used

This project uses **Hamming Distance** to compare DNA sequences.

Hamming distance measures the number of positions at which two sequences differ. It requires sequences to be of equal length.

Example:

- Sequence 1: ATGC  
- Sequence 2: ATGT  

Hamming Distance = 1

This pairwise comparison is used to construct a **distance matrix**, which serves as the input for phylogenetic tree construction algorithms.

---

## Benchmarking

To evaluate the performance of the algorithms, the following metrics are used:

- **Runtime** – measured using `time.perf_counter()`  
- **Memory Usage** – measured using `tracemalloc`  

This allows comparison of both computational efficiency and scalability of the algorithms.

---

## Project Structure

phylo_project/  
│  
├── data/  
│   └── real.fasta  
│  
├── src/  
│   ├── main.py  
│   ├── fasta_utils.py  
│   ├── distance.py  
│   ├── upgma.py  
│   ├── neighbor_joining.py  
│   └── benchmark.py  
│  
├── results/  
│   ├── sequences.txt  
│   ├── distance_matrix.txt  
│   ├── upgma_tree.txt  
│   ├── nj_tree.txt  
│   └── benchmark.txt  
│  
└── README.md  

---

## How to Run

### Step 1: Navigate to the project folder

```bash
cd phylo_project
```
### Step 2: Run the program

```bash
python src/main.py
```
---
## 📊 Output

After running the program, the following files will be generated inside the `results/` folder:

- **sequences.txt** → Contains the input DNA sequences  
- **distance_matrix.txt** → Pairwise Hamming distance matrix  
- **upgma_tree.txt** → Phylogenetic tree generated using UPGMA  
- **nj_tree.txt** → Phylogenetic tree generated using Neighbor Joining  
- **benchmark.txt** → Runtime and memory usage comparison  

---

## 🧠 Key Concepts Used

- **Phylogenetic Trees** – Represent evolutionary relationships between sequences  
- **FASTA Format** – Standard format for storing biological sequences  
- **Hamming Distance** – Measures differences between sequences  
- **Distance Matrix** – Table of pairwise sequence differences  
- **UPGMA** – Clustering-based tree construction algorithm  
- **Neighbor Joining** – Flexible distance-based tree algorithm  
- **Newick Format** – Text format for representing trees  
- **Benchmarking** – Measuring runtime and memory usage  

---

## ⚖️ Algorithm Comparison

| Feature | UPGMA | Neighbor Joining |
|--------|------|----------------|
| Type | Hierarchical clustering | Distance-based optimization |
| Assumption | Constant evolution rate | No assumption |
| Accuracy | Lower | Higher |
| Tree shape | Symmetric | Flexible |

---

## 🚧 Limitations

- Uses simple Hamming distance  
- Requires equal-length sequences  
- Small dataset used for demonstration  
- Does not include Maximum Parsimony  

---

## 🔮 Future Work

- Implement Maximum Parsimony  
- Use larger real-world datasets  
- Add tree visualization  
- Improve distance metrics  

---

## ⭐ Summary

This project demonstrates how phylogenetic trees can be reconstructed from DNA sequences using computational methods. It compares classical algorithms based on their assumptions, performance, and accuracy.
