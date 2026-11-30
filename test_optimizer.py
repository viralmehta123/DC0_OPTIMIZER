
from modules.dependency import DependencyAnalyzer
from modules.graph_builder import ODGBuilder
from modules.clustering import PassClusterer
from modules.sequence_generator import SequenceGenerator
from modules.optimizer import SequenceOptimizer


# Input LLVM IR file
input_file = "input_programs/sample1.ll"


# Step 1: Build the dependency graph
analyzer = DependencyAnalyzer()

odg_builder = ODGBuilder(analyzer)
graph = odg_builder.build_graph()


# Step 2: Perform clustering
clusterer = PassClusterer(
    graph,
    n_clusters=2
)

clusters = clusterer.perform_clustering()


# Step 3: Generate valid optimization sequences
generator = SequenceGenerator(
    graph,
    clusters
)

sequences = generator.generate_sequences()


# Step 4: Create optimizer
optimizer = SequenceOptimizer()


# Step 5: Execute every optimization sequence
results = []

print("\nLLVM Optimization Results")
print("==========================")

for index, sequence in enumerate(sequences, start=1):

    output_file = (
        f"results/optimized/sequence_{index}.ll"
    )

    print(f"\nExecuting Sequence {index}...")
    print(" -> ".join(sequence))

    result = optimizer.execute_sequence(
        input_file,
        output_file,
        sequence
    )

    results.append(result)

    print("Status:", result["status"])
    print("Execution Time:", result["execution_time_ms"], "ms")
    print("Output Size:", result["output_size_bytes"], "bytes")
    print("Saved at:", result["output_file"])


# Step 6: Display comparison
print("\n\nSequence Comparison")
print("===================")

for index, result in enumerate(results, start=1):

    print(
        f"Sequence {index}: "
        f"{result['execution_time_ms']} ms, "
        f"{result['output_size_bytes']} bytes"
    )

print("\nAll optimization sequences executed successfully!")
