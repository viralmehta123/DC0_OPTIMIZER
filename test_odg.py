
from modules.dependency import DependencyAnalyzer
from modules.graph_builder import ODGBuilder


# Step 1: Create dependency analyzer
analyzer = DependencyAnalyzer()


# Step 2: Create ODG builder
odg_builder = ODGBuilder(analyzer)


# Step 3: Construct the ODG
graph = odg_builder.build_graph()


# Step 4: Display graph information
odg_builder.display_graph()


# Step 5: Generate graph visualization
odg_builder.visualize_graph()


print("\nODG construction completed successfully!")
