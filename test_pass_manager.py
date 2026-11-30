
from modules.pass_manager import PassManager

# Create the Pass Manager
manager = PassManager()

# Check LLVM installation
print("Checking LLVM...")
print(manager.check_llvm())

# Select optimization passes
passes = [
    "instcombine",
    "simplifycfg",
    "dce"
]

# Apply optimization
result = manager.run_optimization(
    "sample1.ll",
    "input_programs/optimized_step1.ll",
    passes
)

print("\nOptimization Result:")
print(result)
