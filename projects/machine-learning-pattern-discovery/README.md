# Machine Learning for Pattern Discovery and Model Evaluation

A reproducible Python mini-project that demonstrates **unsupervised clustering** with K-Means and **supervised classification** with a Decision Tree. It uses a small coordinate example and scikit-learn's built-in Iris dataset.

> **Project type:** Academic mini-project · II Year / III Semester · Academic Year 2026–2027  
> **Author:** Mohammed Ayman S  
> **Scope:** Learning exercise; not a deployed or production ML system.

## Results at a glance

| Practical | Data | Method | Observed result |
|---|---|---|---|
| Train/test split | 10 sample records | `train_test_split` | 8 training records, 2 test records |
| Clustering | 9 two-dimensional points | K-Means, `k=3` | 3 clusters and 3 centroids |
| Classification | 150 Iris samples, 4 features, 3 classes | Decision Tree | **93.33% accuracy** on one 30-sample test split |

The Decision Tree correctly classified 28 of the 30 held-out Iris samples. The two errors were one *versicolor* sample predicted as *virginica* and one *virginica* sample predicted as *versicolor*. This is the result for the recorded split and random seed, not a guarantee of future performance.

## Visual results

### K-Means clustering

The points are grouped by their distance from the learned centroids. Point numbers identify the original observations; cluster numbers are arbitrary identifiers, not class rankings.

![K-Means clusters and centroids](results/kmeans_clusters.svg)

### Iris Decision Tree evaluation

Rows show the actual class and columns show the predicted class. The diagonal cells are correct predictions; off-diagonal cells are errors.

![Iris confusion matrix](results/iris_confusion_matrix.svg)

## What this project demonstrates

- Preparing features and labels and creating a separate training and test set.
- Using `stratify` to preserve class proportions in the Iris train/test split.
- Fitting a supervised classifier with `fit()` and generating predictions with `predict()`.
- Applying K-Means to unlabelled coordinates and reading cluster labels and centroids.
- Evaluating classification using accuracy, precision, recall, F1-score, and a confusion matrix.
- Making experiments reproducible with a fixed `random_state`.
- Saving plots and text results so that another person can inspect the run.

## How to run

**Requirements:** Python 3.10 or later.

1. Clone your portfolio repository and move into this project directory:

   ```bash
   git clone https://github.com/MohammedAyman07/MohammedAyman07.git
   cd MohammedAyman07/projects/machine-learning-pattern-discovery
   ```

   Or download this project folder from GitHub.
2. Open a terminal in the project directory.
3. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install dependencies and run the program:

   ```bash
   python -m pip install -r requirements.txt
   python run_ml_miniproject.py
   ```

## Continuous integration

A GitHub Actions workflow runs the automated checks when this project changes in a push or pull request. The same checks can also be run locally with the command below.

### Run the automated checks

The repository includes standard-library `unittest` checks for the split sizes, K-Means outputs, Iris evaluation, and generated plot files:

```bash
python -m unittest discover -s tests -v
```

The repository includes the recorded `results/run_output.txt` and the two SVG visualizations displayed above. Running the script creates or refreshes these files in `results/`:

- `run_output.txt` - dataset details, metrics, confusion matrix, cluster labels, and centroids.
- `kmeans_clusters.png` and `kmeans_clusters.svg` - scatter plot of the three learned clusters and their centroids.
- `iris_confusion_matrix.png` and `iris_confusion_matrix.svg` - confusion matrix for the Iris test predictions.

To choose a different output directory:

```bash
python run_ml_miniproject.py --output-dir my_results
```

## Methodology and implementation choices

### 1. Train/test split

The small ten-record example is split with `test_size=0.20` and `random_state=42`. This produces 8 training records and 2 test records. A separate held-out test set is useful because evaluation should use examples that were not used to fit the model.

### 2. K-Means clustering

The clustering practical uses the nine two-feature coordinate pairs from the classroom example. `KMeans(n_clusters=3, random_state=42, n_init=10)` is fitted without class labels. K-Means repeatedly assigns points to their nearest centroid and updates each centroid to the mean of its assigned points.

The number of clusters (`k=3`) is supplied in advance for this exercise. Since the input is a small illustrative set, the result demonstrates the algorithm rather than a real-world segmentation use case.

### 3. Iris classification and evaluation

The Iris dataset contains 150 observations, four numeric features, and three flower classes. The split uses `test_size=0.20`, `random_state=42`, and `stratify=y`, resulting in 120 training observations and 30 test observations. A `DecisionTreeClassifier` is fitted on the training data; its predictions are compared with the held-out labels.

The confusion matrix and classification report are included because accuracy alone does not show which classes were confused. A Decision Tree does not require feature scaling for this example.

## Key limitations

- The K-Means input contains only nine classroom-example points; it is not a representative real-world dataset.
- The choice of three clusters is specified for the exercise rather than selected through a cluster-validation study.
- The classification result comes from one train/test split with 30 test examples. Cross-validation and hyperparameter tuning have not been performed.
- The Decision Tree uses scikit-learn defaults apart from the fixed random seed.
- The project is an academic demonstration, not a deployed application or production prediction service.

## Repository guide

```text
.
├── README.md
├── CONCEPTS_AND_INTERVIEW_NOTES.md
├── run_ml_miniproject.py
├── requirements.txt
├── .gitignore
├── report/
│   └── Mohammed_Ayman_ML_Report_Public.pdf
└── results/
    ├── run_output.txt
    ├── kmeans_clusters.png
    └── iris_confusion_matrix.png
```

## Report and source material

The `report/` folder contains the academic report prepared for this mini-project. The public copy has the student registration number removed. The practical examples are based on the course materials *Machine Learning Basics (Day 1)* and *Day 4 - Unsupervised Learning & Model Evaluation*.

---

**A note on ownership and scope:** This repository documents a course mini-project and its Python implementation. It is intended to show the concepts practiced, the code used, how to reproduce the outputs, and the limitations of the experiment accurately.