"""Machine Learning evaluation and inspection helpers for Q6."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    precision_recall_curve,
    average_precision_score,
)


def evaluate_classifier(model, X_test, y_test, model_name="Model"):
    """Print classification report and plot PR curve."""
    y_pred = model.predict(X_test)
    print(f"=== Classification Report: {model_name} ===")
    print(classification_report(y_test, y_pred, digits=4))
    
    if hasattr(model, "predict_proba"):
        y_prob = model.predict_proba(X_test)[:, 1]
        ap = average_precision_score(y_test, y_prob)
        print(f"PR-AUC (Average Precision): {ap:.4f}")
        return ap
    return None
