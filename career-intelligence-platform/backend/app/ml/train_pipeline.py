import os
import joblib
import numpy as np
from typing import Dict, Any, Optional, Tuple
from app.ml.dataset_generator import (
    generate_synthetic_student_arrays,
    generate_synthetic_student_dataset,
    CAREER_ROLES,
    SKILL_COLUMNS,
    FEATURE_COLUMNS,
)

try:
    import pandas as pd
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import LabelEncoder
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import accuracy_score, precision_recall_fscore_support
    SKLEARN_AVAILABLE = True
except (ImportError, OSError):
    pd = None
    SKLEARN_AVAILABLE = False


def get_numpy_model_path(save_path: Optional[str]) -> Optional[str]:
    if not save_path:
        return None
    root, ext = os.path.splitext(save_path)
    return f"{root}_numpy{ext or '.joblib'}"


def _stratified_split(
    X: np.ndarray, y_idx: np.ndarray, test_size: float = 0.2, random_state: int = 42
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(random_state)
    train_indices, test_indices = [], []
    for cls in np.unique(y_idx):
        cls_idx = np.where(y_idx == cls)[0]
        rng.shuffle(cls_idx)
        n_test = max(1, int(round(len(cls_idx) * test_size)))
        test_indices.append(cls_idx[:n_test])
        train_indices.append(cls_idx[n_test:])
    train_idx = np.concatenate(train_indices)
    test_idx = np.concatenate(test_indices)
    rng.shuffle(train_idx)
    rng.shuffle(test_idx)
    return X[train_idx], X[test_idx], y_idx[train_idx], y_idx[test_idx]


def _compute_classification_metrics(
    y_true: np.ndarray, y_pred: np.ndarray, num_classes: int
) -> Dict[str, Any]:
    accuracy = float(np.mean(y_true == y_pred))
    precisions, recalls, f1s, supports = [], [], [], []
    for c in range(num_classes):
        tp = float(np.sum((y_pred == c) & (y_true == c)))
        fp = float(np.sum((y_pred == c) & (y_true != c)))
        fn = float(np.sum((y_pred != c) & (y_true == c)))
        sup = float(np.sum(y_true == c))
        p = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        r = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f = (2 * p * r / (p + r)) if (p + r) > 0 else 0.0
        precisions.append(p)
        recalls.append(r)
        f1s.append(f)
        supports.append(sup)

    sup_arr = np.array(supports)
    total_sup = max(float(np.sum(sup_arr)), 1.0)
    w_precision = float(np.sum(np.array(precisions) * sup_arr) / total_sup)
    w_recall = float(np.sum(np.array(recalls) * sup_arr) / total_sup)
    w_f1 = float(np.sum(np.array(f1s) * sup_arr) / total_sup)
    macro_f1 = float(np.mean(f1s))

    return {
        "accuracy": round(accuracy, 4),
        "weighted_f1": round(w_f1, 4),
        "weighted_precision": round(w_precision, 4),
        "weighted_recall": round(w_recall, 4),
        "macro_f1": round(macro_f1, 4),
    }


def _train_numpy_softmax_model(save_path: Optional[str] = None) -> Dict[str, Any]:
    """Trains a pure-NumPy Multinomial Softmax Classifier on synthetic student skill profiles."""
    print("Generating student skill dataset for NumPy ML training...")
    X, y_raw, feature_cols = generate_synthetic_student_arrays(n_samples=6000, random_state=42)

    classes = sorted(CAREER_ROLES)
    class_to_idx = {c: i for i, c in enumerate(classes)}
    y_idx = np.array([class_to_idx[label] for label in y_raw], dtype=np.int64)
    num_classes = len(classes)

    X_train, X_test, y_train, y_test = _stratified_split(X, y_idx, test_size=0.2, random_state=42)

    # Feature standardization
    mean = X_train.mean(axis=0)
    std = np.where(X_train.std(axis=0) > 1e-6, X_train.std(axis=0), 1.0)
    X_train_s = (X_train - mean) / std
    X_test_s = (X_test - mean) / std

    # Mini-batch SGD with momentum + L2 regularization
    rng = np.random.default_rng(42)
    n_features = X_train_s.shape[1]
    W = np.zeros((n_features, num_classes), dtype=np.float64)
    b = np.zeros(num_classes, dtype=np.float64)
    vW = np.zeros_like(W)
    vb = np.zeros_like(b)

    lr = 0.25
    reg = 1e-3
    momentum = 0.9
    batch_size = 256
    epochs = 45

    n_train = X_train_s.shape[0]
    for epoch in range(epochs):
        perm = rng.permutation(n_train)
        cur_lr = lr * (0.97 ** epoch)
        for start in range(0, n_train, batch_size):
            batch_idx = perm[start:start + batch_size]
            xb = X_train_s[batch_idx]
            yb = y_train[batch_idx]
            m = len(yb)

            logits = xb @ W + b
            logits -= np.max(logits, axis=1, keepdims=True)
            exp_scores = np.exp(logits)
            probs = exp_scores / np.sum(exp_scores, axis=1, keepdims=True)

            grad_logits = probs
            grad_logits[np.arange(m), yb] -= 1.0
            grad_logits /= m

            gW = xb.T @ grad_logits + reg * W
            gb = np.sum(grad_logits, axis=0)

            vW = momentum * vW - cur_lr * gW
            vb = momentum * vb - cur_lr * gb
            W += vW
            b += vb

    # Evaluate on held-out test set
    test_logits = X_test_s @ W + b
    y_pred = np.argmax(test_logits, axis=1)
    metrics = _compute_classification_metrics(y_test, y_pred, num_classes)
    metrics["test_samples"] = int(len(y_test))
    metrics["train_samples"] = int(len(y_train))
    metrics["engine"] = "NumPy Multinomial Softmax Classifier"

    print("NumPy ML Model Evaluation Results:")
    print(f" - Accuracy: {metrics['accuracy'] * 100:.2f}%")
    print(f" - Weighted F1: {metrics['weighted_f1'] * 100:.2f}%")
    print(f" - Macro F1: {metrics['macro_f1'] * 100:.2f}%")

    artifact = {
        "model_type": "numpy_softmax",
        "weights": W,
        "bias": b,
        "mean": mean,
        "std": std,
        "feature_names": feature_cols,
        "metrics": metrics,
        "classes": classes,
    }

    target_path = get_numpy_model_path(save_path)
    if target_path:
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        joblib.dump(artifact, target_path)
        print(f"Serialized NumPy ML artifact saved to: {target_path}")

    return artifact


def train_and_evaluate_model(save_path: str = None) -> dict:
    """Trains and serializes the AI/ML career role classification model."""
    if not SKLEARN_AVAILABLE:
        return _train_numpy_softmax_model(save_path)

    print("Generating student skill dataset for ML training...")
    df = generate_synthetic_student_dataset(n_samples=6000, random_state=42)

    feature_cols = SKILL_COLUMNS + ["cgpa", "project_count", "certification_count"]
    X = df[feature_cols]
    y_raw = df["target_career"]

    le = LabelEncoder()
    y = le.fit_transform(y_raw)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print(f"Training set: {len(X_train)} samples, Test set: {len(X_test)} samples.")
    print("Training Random Forest Classifier...")

    model = RandomForestClassifier(
        n_estimators=120,
        max_depth=16,
        min_samples_split=4,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average="weighted")
    _, _, macro_f1, _ = precision_recall_fscore_support(y_test, y_pred, average="macro")

    metrics = {
        "accuracy": round(float(acc), 4),
        "weighted_f1": round(float(f1), 4),
        "weighted_precision": round(float(precision), 4),
        "weighted_recall": round(float(recall), 4),
        "macro_f1": round(float(macro_f1), 4),
        "test_samples": len(y_test),
        "train_samples": len(y_train)
    }

    print("Model Evaluation Results:")
    print(f" - Accuracy: {metrics['accuracy'] * 100:.2f}%")
    print(f" - Weighted F1: {metrics['weighted_f1'] * 100:.2f}%")
    print(f" - Macro F1: {metrics['macro_f1'] * 100:.2f}%")

    artifact = {
        "model_type": "sklearn_rf",
        "model": model,
        "label_encoder": le,
        "feature_names": feature_cols,
        "metrics": metrics,
        "classes": list(le.classes_)
    }

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        joblib.dump(artifact, save_path)
        print(f"Serialized model artifact successfully saved to: {save_path}")

    return artifact


if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    model_dir = os.path.join(current_dir, "models")
    target_path = os.path.join(model_dir, "career_classifier.joblib")
    train_and_evaluate_model(target_path)
