# Concepts and Interview Notes

This note explains the main ideas used in the mini-project. Use it to revise the code and prepare to explain the implementation in your own words.

## 1. Supervised vs. unsupervised learning

- **Supervised learning** uses examples with known target labels. In this project, the Iris flower class is known during training, and a Decision Tree learns to predict that class from the four input features.
- **Unsupervised learning** receives data without target labels and looks for structure. In this project, K-Means receives only the nine coordinate pairs and groups them by similarity.

## 2. Training data and test data

`train_test_split` separates the examples into two parts. The classifier learns from the training data. The test data is held back and used to estimate how well the fitted model predicts examples it did not train on.

For the Iris practical, `test_size=0.20` creates 120 training observations and 30 test observations. `stratify=y` keeps the class proportions represented in both portions. `random_state=42` makes the split repeatable for the same data and library behaviour.

## 3. Decision Tree classifier

A Decision Tree makes predictions by learning a sequence of feature-based questions (splits). A new observation moves through the learned branches until it reaches a leaf that gives the predicted class.

In the script:

1. `load_iris()` loads the sample dataset.
2. `train_test_split(...)` creates training and testing portions.
3. `DecisionTreeClassifier(...).fit(x_train, y_train)` learns from the training observations.
4. `predict(x_test)` predicts the classes of the held-out observations.
5. The predictions are compared with `y_test` using classification metrics.

## 4. Classification metrics

- **Accuracy:** number of correct predictions divided by the total number of predictions.
- **Precision:** among observations predicted as a class, the proportion that truly belong to that class.
- **Recall:** among observations that truly belong to a class, the proportion correctly found by the model.
- **F1-score:** the harmonic mean of precision and recall; it balances the two.
- **Support:** number of actual test observations belonging to a class.

The observed accuracy is `28 / 30 = 0.9333`, or **93.33%**. The test set is small, so this one result should not be treated as a guarantee of generalisation.

## 5. Confusion matrix

The confusion matrix is read with actual classes in rows and predicted classes in columns. Its diagonal entries count correct predictions. Off-diagonal entries count mistakes.

For this run:

```text
[[10  0  0]
 [ 0  9  1]
 [ 0  1  9]]
```

- All 10 *setosa* observations were classified correctly.
- 9 of 10 *versicolor* observations were classified correctly; 1 was predicted as *virginica*.
- 9 of 10 *virginica* observations were classified correctly; 1 was predicted as *versicolor*.

## 6. K-Means clustering

K-Means is an unsupervised algorithm that divides observations into a chosen number of clusters. Each cluster is represented by a centroid (the mean position of its assigned observations).

The basic process is:

1. Choose the number of clusters, `k`.
2. Initialise `k` centroids.
3. Assign each observation to its nearest centroid.
4. Recalculate each centroid as the mean of the points assigned to it.
5. Repeat assignment and update until the assignments stabilise.

This project uses `k=3`, `random_state=42`, and `n_init=10`. Cluster IDs such as 0, 1, and 2 are arbitrary labels; they do not indicate quality, rank, or a known category.

## Questions to practise explaining

**Why keep test data separate from training data?**  
To estimate performance on examples that were not used to fit the model. Evaluating only on training data can give an overly optimistic picture.

**Why use `stratify=y` for the Iris split?**  
To keep the three flower classes represented in approximately the same proportions in the training and test portions.

**Why is K-Means called unsupervised?**  
Because the algorithm receives feature values but no correct class labels. It groups observations based on their positions and the selected distance measure.

**What does the 93.33% result mean here?**  
The Decision Tree correctly predicted 28 of the 30 Iris observations in this specific held-out test set. It does not prove the model will achieve the same score on every new sample.

**What would you improve next?**  
Use cross-validation, compare the Decision Tree with a simple baseline and other classifiers, test selected tree depths, and evaluate on a larger or different dataset. For clustering, examine whether three clusters is justified and use a suitable validation measure.

---

The best way to use these notes is to run the script, inspect the confusion matrix and K-Means plot, and practise explaining what each line of the implementation contributes.