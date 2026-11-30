
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from modules.dependency import DependencyAnalyzer
from modules.graph_builder import ODGBuilder
from modules.clustering import PassClusterer
from modules.sequence_generator import SequenceGenerator
from modules.benchmark import BenchmarkRunner
from modules.best_selector import BestSequenceSelector


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="DCO Compiler Optimizer",
    page_icon="⚙️",
    layout="wide"
)


# ==========================================================
# 2. DASHBOARD HEADER
# ==========================================================

st.title("DCO - Intelligent Compiler Optimization System")

st.write(
    "A dependence-based compiler optimization system "
    "using graph clustering and performance benchmarking."
)

st.divider()


# ==========================================================
# 3. PROJECT OVERVIEW
# ==========================================================

st.subheader("Project Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Optimization Passes", "4")
col2.metric("Clustering Algorithm", "K-Means")
col3.metric("Benchmark Repetitions", "5")

st.divider()


# ==========================================================
# 4. INPUT LLVM FILE
# ==========================================================

st.subheader("Input LLVM Intermediate Representation")

input_file = Path("input_programs/sample1.ll")

if input_file.exists():
    st.success(f"Input file found: {input_file}")
else:
    st.error(
        "Input LLVM IR file not found. "
        "Check input_programs/sample1.ll."
    )


# ==========================================================
# 5. RUN COMPILER OPTIMIZATION
# ==========================================================

if st.button(
    "Run Compiler Optimization",
    type="primary",
    disabled=not input_file.exists()
):

    try:

        with st.spinner("Running compiler optimization..."):

            # STEP 1: DEPENDENCY ANALYSIS

            analyzer = DependencyAnalyzer()

            dependencies = list(analyzer.graph.edges())


            # STEP 2: BUILD OPTIMIZATION DEPENDENCE GRAPH

            graph_builder = ODGBuilder(analyzer)

            graph = graph_builder.build_graph()

            graph_builder.visualize_graph(
                "results/graphs/odg.png"
            )


            # STEP 3: K-MEANS CLUSTERING

            clusterer = PassClusterer(
                graph,
                n_clusters=2
            )

            clusters = clusterer.perform_clustering()


            # STEP 4: GENERATE OPTIMIZATION SEQUENCES

            generator = SequenceGenerator(
                graph,
                clusters
            )

            sequences = generator.generate_sequences()


            # STEP 5: BENCHMARK OPTIMIZATION SEQUENCES

            benchmark = BenchmarkRunner(
                repetitions=5
            )

            benchmark_results = benchmark.run_benchmarks(
                str(input_file),
                sequences
            )

            benchmark.save_results(
                benchmark_results
            )


            # STEP 6: SELECT BEST OPTIMIZATION SEQUENCE

            selector = BestSequenceSelector(
                time_weight=0.7,
                size_weight=0.3
            )

            results = selector.load_results(
                "results/benchmark_results.csv"
            )

            ranked_results = selector.rank_sequences(
                results
            )

            best = selector.select_best(
                ranked_results
            )

            selector.save_best(
                best,
                "results/best_sequence.json"
            )


            # SAVE RESULTS IN SESSION STATE

            st.session_state["dependencies"] = dependencies
            st.session_state["clusters"] = clusters
            st.session_state["sequences"] = sequences
            st.session_state["benchmark_results"] = ranked_results
            st.session_state["best"] = best
            st.session_state["completed"] = True


        st.success(
            "Compiler optimization completed successfully!"
        )

    except Exception as error:

        st.error(f"Optimization failed: {error}")


st.divider()


# ==========================================================
# 6. DISPLAY RESULTS
# ==========================================================

if st.session_state.get("completed", False):


    # ------------------------------------------------------
    # SECTION 1: OPTIMIZATION DEPENDENCE GRAPH
    # ------------------------------------------------------

    st.header("1. Optimization Dependence Graph")

    graph_file = Path("results/graphs/odg.png")

    if graph_file.exists():

        st.image(
            str(graph_file),
            caption="Optimization Dependence Graph",
            width="stretch"
        )

    else:

        st.warning("ODG image was not found.")


    # ------------------------------------------------------
    # SECTION 2: K-MEANS CLUSTERING
    # ------------------------------------------------------

    st.header("2. K-Means Clustering")

    clusters = st.session_state["clusters"]

    cluster_columns = st.columns(
        max(1, len(clusters))
    )

    for index, (cluster_name, passes) in enumerate(
        clusters.items()
    ):

        with cluster_columns[index]:

            with st.container(border=True):

                st.subheader(cluster_name)

                for optimization_pass in passes:

                    st.write(f"• {optimization_pass}")


    # ------------------------------------------------------
    # SECTION 3: GENERATED OPTIMIZATION SEQUENCES
    # ------------------------------------------------------

    st.header("3. Generated Optimization Sequences")

    sequences = st.session_state["sequences"]

    for index, sequence in enumerate(
        sequences,
        start=1
    ):

        st.write(
            f"**Sequence {index}:** "
            + " → ".join(sequence)
        )


    # ------------------------------------------------------
    # SECTION 4: BENCHMARK RESULTS
    # ------------------------------------------------------

    st.header("4. Benchmark Results")

    ranked_results = st.session_state["benchmark_results"]

    benchmark_df = pd.DataFrame(ranked_results)

    # Convert numeric columns safely

    benchmark_df["average_time_ms"] = pd.to_numeric(
        benchmark_df["average_time_ms"],
        errors="coerce"
    )

    benchmark_df["output_size_bytes"] = pd.to_numeric(
        benchmark_df["output_size_bytes"],
        errors="coerce"
    )

    benchmark_df["final_score"] = pd.to_numeric(
        benchmark_df["final_score"],
        errors="coerce"
    )

    st.dataframe(
        benchmark_df[
            [
                "sequence_number",
                "sequence",
                "average_time_ms",
                "output_size_bytes",
                "final_score"
            ]
        ],
        width="stretch",
        hide_index=True
    )


    # ------------------------------------------------------
    # SECTION 5: EXECUTION TIME COMPARISON GRAPH
    # ------------------------------------------------------

    st.header("5. Execution Time Comparison")

    # Sort sequences by their original sequence number

    chart_df = benchmark_df.sort_values(
        by="sequence_number"
    ).copy()

    # Remove rows with invalid execution times

    chart_df = chart_df.dropna(
        subset=["average_time_ms"]
    )

    if not chart_df.empty:

        sequence_labels = [
            f"Sequence {int(number)}"
            for number in chart_df["sequence_number"]
        ]

        execution_times = [
            float(value)
            for value in chart_df["average_time_ms"]
        ]

        # Calculate graph limits

        maximum_time = max(execution_times)

        if maximum_time <= 0:
            graph_maximum = 1.0
        else:
            graph_maximum = maximum_time * 1.20

        # Create a new figure

        fig, ax = plt.subplots(
            figsize=(10, 5)
        )

        # Draw vertical bars

        positions = list(range(len(sequence_labels)))

        bars = ax.bar(
            positions,
            execution_times,
            width=0.55
        )

        # Display actual execution times above bars

        for position, value in zip(
            positions,
            execution_times
        ):

            ax.annotate(
                f"{value:.3f} ms",
                xy=(position, value),
                xytext=(0, 8),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=10,
                fontweight="bold"
            )

        # Configure X-axis

        ax.set_xticks(positions)

        ax.set_xticklabels(
            sequence_labels,
            fontsize=10
        )

        # Configure title and axis labels

        ax.set_title(
            "Average Execution Time of Optimization Sequences",
            fontsize=14,
            fontweight="bold",
            pad=18
        )

        ax.set_xlabel(
            "Optimization Sequences",
            fontsize=11
        )

        ax.set_ylabel(
            "Average Execution Time (milliseconds)",
            fontsize=11
        )

        # IMPORTANT: Set normal, zero-based Y-axis

        ax.set_ylim(
            bottom=0,
            top=graph_maximum
        )

        # Improve readability

        ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.4
        )

        ax.set_axisbelow(True)

        fig.tight_layout()

        st.pyplot(
            fig,
            width="stretch"
        )

        plt.close(fig)

    else:

        st.warning(
            "No valid execution-time values are available."
        )


    # ------------------------------------------------------
    # SECTION 6: BEST OPTIMIZATION SEQUENCE
    # ------------------------------------------------------

    st.header("6. Best Optimization Sequence")

    best = st.session_state["best"]

    st.success(
        "Best optimization sequence selected successfully!"
    )

    st.write("**Selected Optimization Sequence:**")

    st.code(best["sequence"])

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Execution Time",
        f'{float(best["average_time_ms"]):.3f} ms'
    )

    col2.metric(
        "Output Size",
        f'{int(best["output_size_bytes"])} bytes'
    )

    col3.metric(
        "Final Score",
        f'{float(best["final_score"]):.4f}'
    )


    # ------------------------------------------------------
    # FOOTER
    # ------------------------------------------------------

    st.divider()

    st.caption(
        "DCO - Dependence-Based Intelligent Compiler Optimization System"
    )
