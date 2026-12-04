"""Machine learning mini-project: K-Means clustering and Iris classification.

Run from the project directory with:
    python run_ml_miniproject.py

Generated files are saved to ./results by default. Use --output-dir to change
that location.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Save plots on computers without a display.
import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

RANDOM_STATE = 42


def run_small_train_test_split() -> tuple[int, int]:
    """Split the ten-record classroom example into train and test portions."""
    features = [[value] for value in range(2, 12)]
    labels = [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]
    x_train, x_test, _, _ = train_test_split(
        features, labels, test_size=0.20, random_state=RANDOM_STATE
    )
    return len(x_train), len(x_test)


def run_kmeans(output_dir: Path) -> tuple[np.ndarray, np.ndarray]:
    """Group the nine two-dimensional example points into three clusters."""
    points = np.array([
        [2, 3], [3, 4], [3, 2],
        [8, 8], [9, 10], [8, 9],
        [1, 1], [2, 1], [10, 9],
    ])

    # Unsupervised learning: the algorithm receives coordinates, not labels.
    model = KMeans(n_clusters=3, random_state=RANDOM_STATE, n_init=10)
    model.fit(points)
    cluster_labels = model.labels_
    centroids = model.cluster_centers_

    fig, ax = plt.subplots(figsize=(8, 5), dpi=160)
    for cluster_id in sorted(np.unique(cluster_labels)):
        members = points[cluster_labels == cluster_id]
        ax.scatter(members[:, 0], members[:, 1], s=85,
                   label=f"Cluster {cluster_id + 1}")
    ax.scatter(centroids[:, 0], centroids[:, 1], marker="X", s=190,
               edgecolor="black", linewidth=1, label="Centroids")
    for number, (x_value, y_value) in enumerate(points, start=1):
        ax.annotate(str(number), (x_value, y_value), xytext=(5, 5),
                    textcoords="offset points", fontsize=8)
    ax.set_title("K-Means clustering - nine input observations")
    ax.set_xlabel("Feature 1")
    ax.set_ylabel("Feature 2")
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_dir / "kmeans_clusters.png", bbox_inches="tight")
    fig.savefig(output_dir / "kmeans_clusters.svg", bbox_inches="tight")
    plt.close(fig)
    return cluster_labels, centroids


def run_iris_decision_tree(output_dir: Path) -> tuple[float, np.ndarray, str]:
    """Train a Decision Tree on Iris data and evaluate held-out observations."""
    iris = load_iris()
    features, labels = iris.data, iris.target

    # Stratification keeps the three flower classes represented in both sets.
    x_train, x_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.20, random_state=RANDOM_STATE,
        stratify=labels
    )
    classifier = DecisionTreeClassifier(random_state=RANDOM_STATE)
    classifier.fit(x_train, y_train)
    predictions = classifier.predict(x_test)

    accuracy = accuracy_score(y_test, predictions)
    matrix = confusion_matrix(y_test, predictions)
    report = classification_report(
        y_test, predictions, target_names=iris.target_names, zero_division=0
    )

    # Matrix rows are actual classes; columns are predicted classes.
    fig, ax = plt.subplots(figsize=(7, 5), dpi=160)
    image = ax.imshow(matrix, interpolation="nearest")
    ax.set_title("Decision Tree - Iris test-set confusion matrix")
    ax.set_xlabel("Predicted class")
    ax.set_ylabel("Actual class")
    ax.set_xticks(range(len(iris.target_names)), iris.target_names, rotation=15)
    ax.set_yticks(range(len(iris.target_names)), iris.target_names)
    for row in range(matrix.shape[0]):
        for column in range(matrix.shape[1]):
            ax.text(column, row, str(matrix[row, column]), ha="center",
                    va="center", fontsize=11)
    fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    fig.savefig(output_dir / "iris_confusion_matrix.png", bbox_inches="tight")
    fig.savefig(output_dir / "iris_confusion_matrix.svg", bbox_inches="tight")
    plt.close(fig)
    return accuracy, matrix, report


def build_summary(
    output_dir: Path,
    train_count: int,
    test_count: int,
    accuracy: float,
    confusion: np.ndarray,
    report: str,
    cluster_labels: np.ndarray,
    centroids: np.ndarray,
) -> str:
    """Write a readable summary of the experiment outputs."""
    lines = [
        "MACHINE LEARNING MINI-PROJECT",
        "=" * 34,
        "",
        "PRACTICAL 1 - TRAIN / TEST SPLIT",
        f"Training records : {train_count}",
        f"Testing records  : {test_count}",
        "",
        "PRACTICAL 2 - IRIS DECISION TREE",
        "Dataset          : 150 samples",
        "Features         : 4",
        "Classes          : 3",
        "Train / test     : 120 / 30",
        f"Accuracy         : {accuracy:.4f} ({accuracy * 100:.2f}%)",
        "Confusion matrix (actual rows, predicted columns):",
        str(confusion),
        "",
        "Classification report:",
        report.rstrip(),
        "",
        "PRACTICAL 3 - K-MEANS",
        f"Cluster labels   : {cluster_labels.tolist()}",
        "Centroids:",
        np.array2string(centroids, precision=2),
        "",
        "Notes:",
        "- Cluster IDs are labels, not rankings or meaningful class names.",
        "- Accuracy is measured on one 30-sample test split.",
        "- These examples are educational demonstrations, not production models.",
    ]
    summary = "\n".join(lines) + "\n"
    (output_dir / "run_output.txt").write_text(summary, encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run K-Means clustering and Iris Decision Tree evaluation."
    )
    parser.add_argument(
        "--output-dir", type=Path, default=Path("results"),
        help="Directory for generated plots and output text (default: results)."
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    train_count, test_count = run_small_train_test_split()
    cluster_labels, centroids = run_kmeans(args.output_dir)
    accuracy, confusion, report = run_iris_decision_tree(args.output_dir)
    summary = build_summary(
        args.output_dir, train_count, test_count, accuracy, confusion,
        report, cluster_labels, centroids
    )
    print(summary)
    print(f"Generated files: {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
