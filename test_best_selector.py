
from modules.best_selector import BestSequenceSelector


# Step 1: Create the selector
selector = BestSequenceSelector(
    time_weight=0.7,
    size_weight=0.3
)


# Step 2: Load benchmark results
results = selector.load_results(
    "results/benchmark_results.csv"
)


# Step 3: Rank all optimization sequences
ranked_results = selector.rank_sequences(results)


# Step 4: Display the ranking
print("\nOPTIMIZATION SEQUENCE RANKING")
print("=============================")

for rank, result in enumerate(ranked_results, start=1):

    print(f"\nRank {rank}")
    print("Sequence:", result["sequence"])
    print("Average Time:", result["average_time_ms"], "ms")
    print("Output Size:", result["output_size_bytes"], "bytes")
    print("Time Score:", result["time_score"])
    print("Size Score:", result["size_score"])
    print("Final Score:", result["final_score"])


# Step 5: Select the best sequence
best = selector.select_best(ranked_results)


print("\n\nBEST OPTIMIZATION SEQUENCE")
print("==========================")

print("Sequence:", best["sequence"])
print("Average Time:", best["average_time_ms"], "ms")
print("Output Size:", best["output_size_bytes"], "bytes")
print("Final Score:", best["final_score"])


# Step 6: Save the best sequence
selector.save_best(
    best,
    "results/best_sequence.json"
)


print("\nBest sequence selection completed successfully!")
