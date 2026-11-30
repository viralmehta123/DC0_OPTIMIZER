
from modules.dependency import DependencyAnalyzer
from modules.graph_builder import ODGBuilder
from modules.clustering import PassClusterer
from modules.sequence_generator import SequenceGenerator
from modules.benchmark import BenchmarkRunner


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


# Step 3: Generate optimization sequences
generator = SequenceGenerator(
    graph,
    clusters
)

sequences = generator.generate_sequences()


# Step 4: Create benchmark runner
benchmark = BenchmarkRunner(repetitions=5)


# Step 5: Run benchmarks
results = benchmark.run_benchmarks(
    input_file,
    sequences
)


# Step 6: Display comparison
print("\n\nFINAL BENCHMARK COMPARISON")
print("==========================")

for result in results:

    print(f"\nSequence {result['sequence_number']}")
    print("Optimization:", result["sequence"])
    print("Average Time:", result["average_time_ms"], "ms")
    print("Minimum Time:", result["minimum_time_ms"], "ms")
    print("Maximum Time:", result["maximum_time_ms"], "ms")
    print("Output Size:", result["output_size_bytes"], "bytes")


# Step 7: Save results to CSV
benchmark.save_results(results)


print("\nBenchmarking completed successfully!")
