
from modules.dependency import DependencyAnalyzer
from modules.graph_builder import ODGBuilder
from modules.clustering import PassClusterer
from modules.sequence_generator import SequenceGenerator


# Step 1: Create dependency analyzer
analyzer = DependencyAnalyzer()


# Step 2: Build the Optimization Dependence Graph
odg_builder = ODGBuilder(analyzer)
graph = odg_builder.build_graph()


# Step 3: Perform K-Means clustering
clusterer = PassClusterer(
    graph,
    n_clusters=2
)

clusters = clusterer.perform_clustering()


# Step 4: Generate optimization sequences
generator = SequenceGenerator(
    graph,
    clusters
)


# Step 5: Display generated sequences
sequences = generator.display_sequences()


print("\nSequence generation completed successfully!")
