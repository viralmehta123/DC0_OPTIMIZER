
from modules.dependency import DependencyAnalyzer


# Create dependency analyzer
analyzer = DependencyAnalyzer()


# Display all dependency relationships
analyzer.display_dependencies()


# Find dependencies of DCE
print("\nDependencies of DCE:")
print(analyzer.get_dependencies("dce"))


# Find dependents of mem2reg
print("\nPasses potentially enabled by mem2reg:")
print(analyzer.get_dependents("mem2reg"))


# Generate a valid execution order
print("\nSuggested execution order:")
print(analyzer.get_execution_order())
