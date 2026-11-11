"""Machine Learning evaluation, cross-validation, and interpretation utilities."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    precision_recall_curve,
    average_precision_score,
    f1_score,
)


def evaluate_multiclass(model, X_test, y_test, labels=None, model_name="Multiclass Model"):
    """Evaluate multiclass classifier (e.g. for Q2: DS vs DE vs DA)."""
    y_pred = model.predict(X_test)
    print(f"=== Classification Report: {model_name} ===")
    print(classification_report(y_test, y_pred, target_names=labels, digits=4))
    
    macro_f1 = f1_score(y_test, y_pred, average="macro")
    print(f"Macro-F1 Score: {macro_f1:.4f}")
    
    cm = confusion_matrix(y_test, y_pred, labels=labels)
    fig, ax = plt.subplots(figsize=(6, 5))
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)
    disp.plot(cmap="Blues", ax=ax, values_format="d")
    ax.set_title(f"Confusion Matrix: {model_name} (Macro-F1={macro_f1:.3f})")
    plt.tight_layout()
    plt.show()
    return {"macro_f1": macro_f1, "confusion_matrix": cm}


def evaluate_binary(model, X_test, y_test, model_name="Binary Model"):
    """Evaluate binary classifier (e.g. for Q6: Associate vs Mid-Senior)."""
    y_pred = model.predict(X_test)
    print(f"=== Classification Report: {model_name} ===")
    print(classification_report(y_test, y_pred, digits=4))
    
    macro_f1 = f1_score(y_test, y_pred, average="macro")
    print(f"Macro-F1: {macro_f1:.4f}")
    
    ap = None
    if hasattr(model, "predict_proba"):
        y_prob = model.predict_proba(X_test)[:, 1]
        ap = average_precision_score(y_test, y_prob)
        print(f"PR-AUC (Average Precision): {ap:.4f}")
        
        precision, recall, _ = precision_recall_curve(y_test, y_prob)
        fig, ax = plt.subplots(figsize=(6, 5))
        ax.plot(recall, precision, label=f"PR curve (AP = {ap:.3f})", color="darkorange", lw=2)
        ax.set_xlabel("Recall")
        ax.set_ylabel("Precision")
        ax.set_title(f"Precision-Recall Curve: {model_name}")
        ax.legend(loc="lower left")
        plt.tight_layout()
        plt.show()
        
    return {"macro_f1": macro_f1, "pr_auc": ap}


def plot_top_features(features, importances, top_n=20, title="Top Features"):
    """Plot horizontal bar chart for top N feature importances or coefficients."""
    df = pd.DataFrame({"Feature": features, "Importance": importances})
    df = df.sort_values(by="Importance", ascending=False).head(top_n)
    
    plt.figure(figsize=(10, max(6, top_n * 0.3)))
    sns.barplot(data=df, x="Importance", y="Feature", palette="viridis")
    plt.title(title, fontsize=14, weight="bold")
    plt.xlabel("Importance / Effect Size")
    plt.ylabel("Feature")
    plt.tight_layout()
    plt.show()
