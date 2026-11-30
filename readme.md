
# DCO - Intelligent Compiler Optimization System

## 1. Introduction

DCO is a simplified dependence-based compiler optimization
system that uses optimization pass dependencies, graph
clustering, optimization sequence generation and performance
benchmarking to identify a suitable optimization sequence.

The project uses LLVM to execute optimization passes and
Python to implement the optimization workflow.

## 2. Objectives

- Analyze dependencies between compiler optimization passes.
- Construct an Optimization Dependence Graph (ODG).
- Group optimization passes using K-Means clustering.
- Generate valid optimization sequences.
- Execute sequences using LLVM.
- Benchmark execution time and output size.
- Select the best sequence using a weighted scoring method.
- Display results through a Streamlit dashboard.

## 3. Technologies Used

- Python
- C Programming Language
- LLVM and Clang
- NetworkX
- Scikit-learn
- NumPy
- Pandas
- Matplotlib
- Streamlit

## 4. Optimization Passes

The project uses four LLVM optimization passes:

1. mem2reg
2. instcombine
3. simplifycfg
4. dce

## 5. System Modules

| Module | Function |
|---|---|
| Pass Manager | Executes LLVM optimization passes |
| Dependency Analyzer | Models relationships between passes |
| Graph Builder | Constructs and visualizes the ODG |
| Clustering | Groups passes using K-Means |
| Sequence Generator | Generates valid optimization sequences |
| Optimizer | Executes sequences using LLVM |
| Benchmark | Measures execution time and output size |
| Best Selector | Ranks and selects the best sequence |
| Streamlit App | Displays the complete workflow |

## 6. Optimization Workflow

1. Load LLVM Intermediate Representation.
2. Analyze optimization pass dependencies.
3. Construct the Optimization Dependence Graph.
4. Apply K-Means clustering.
5. Generate optimization sequences.
6. Execute sequences using LLVM.
7. Measure execution time and output size.
8. Calculate weighted performance scores.
9. Select the best optimization sequence.
10. Display results in the dashboard.

## 7. Performance Evaluation

The system evaluates optimization sequences using:

- Average execution time
- Optimized LLVM IR output size
- Weighted final score

The current scoring configuration assigns:
- 70% weight to execution time.
- 30% weight to output size.

A lower final score represents a better result under
this scoring configuration.

## 8. How to Run the Project

Install the required packages:

python -m pip install streamlit pandas matplotlib networkx scikit-learn numpy

Run the dashboard:

python -m streamlit run app.py

Open the local URL displayed in the terminal.

## 9. Limitations

- The dependency relationships are currently based on
  manually defined heuristic rules.
- Edge weights are illustrative.
- Clustering uses graph adjacency features.
- Sequence generation uses topological sorting.
- The implementation is a simplified educational
  adaptation and not an exact reproduction of the
  complete research paper.

## 10. Conclusion

The project demonstrates how dependency analysis,
graph clustering, compiler optimization and benchmarking
can be combined into an intelligent optimization workflow.

It provides a visual interface for comparing optimization
sequences and selecting one according to a weighted
performance metric.
