"""Visualization utilities to maintain standard plotting aesthetics across all notebooks.
Enforces rubric: title, axes labels with units, legend, clear annotations.
"""
import matplotlib.pyplot as plt
import seaborn as sns


def set_plotting_style():
    """Apply consistent styling across team notebooks."""
    sns.set_theme(style="whitegrid", font="sans-serif")
    plt.rcParams["figure.figsize"] = (10, 6)
    plt.rcParams["axes.titlesize"] = 14
    plt.rcParams["axes.titleweight"] = "bold"
    plt.rcParams["axes.labelsize"] = 12
    plt.rcParams["xtick.labelsize"] = 10
    plt.rcParams["ytick.labelsize"] = 10
    plt.rcParams["legend.fontsize"] = 10
