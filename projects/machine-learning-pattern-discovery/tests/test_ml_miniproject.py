"""Small automated checks for the machine-learning practicals."""

from pathlib import Path
import tempfile
import unittest

import numpy as np

from run_ml_miniproject import (
    run_iris_decision_tree,
    run_kmeans,
    run_small_train_test_split,
)


class MiniProjectTests(unittest.TestCase):
    def test_small_example_split_has_expected_sizes(self) -> None:
        self.assertEqual(run_small_train_test_split(), (8, 2))

    def test_kmeans_returns_three_clusters_and_saves_plot(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_dir = Path(temporary_directory)
            labels, centroids = run_kmeans(output_dir)

            self.assertEqual(labels.shape, (9,))
            self.assertEqual(centroids.shape, (3, 2))
            self.assertEqual(len(np.unique(labels)), 3)
            self.assertTrue((output_dir / "kmeans_clusters.png").is_file())
            self.assertTrue((output_dir / "kmeans_clusters.svg").is_file())

    def test_iris_classifier_metrics_and_plot(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_dir = Path(temporary_directory)
            accuracy, matrix, report = run_iris_decision_tree(output_dir)

            self.assertAlmostEqual(accuracy, 28 / 30, places=6)
            self.assertEqual(matrix.shape, (3, 3))
            self.assertEqual(int(matrix.sum()), 30)
            self.assertIn("setosa", report)
            self.assertTrue((output_dir / "iris_confusion_matrix.png").is_file())
            self.assertTrue((output_dir / "iris_confusion_matrix.svg").is_file())


if __name__ == "__main__":
    unittest.main()
