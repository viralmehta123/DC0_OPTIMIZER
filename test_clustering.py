
from modules.dependency import DependencyAnalyzer
from modules.graph_builder import ODGBuilder
from modules.clustering import PassClusterer


# Step 1: Create dependency analyzer
analyzer = DependencyAnalyzer()


# Step 2: Build the Optimization Dependence Graph
odg_builder = ODGBuilder(analyzer)

graph = odg_builder.build_graph()


# Step 3: Create the clustering object
clusterer = PassClusterer(
    graph,
    n_clusters=2
)


# Step 4: Display the clusters
clusters = clusterer.display_clusters()


print("\nClustering completed successfully!")
