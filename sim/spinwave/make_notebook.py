import json
src = open("kaggle_run.py").read()
code_cell = {"cell_type": "code", "execution_count": None, "metadata": {},
             "outputs": [], "source": src.splitlines(keepends=True)}
md_cell = {"cell_type": "markdown", "metadata": {},
           "source": ["# Spin-wave interference (LLG solver) — Kaggle GPU\n",
                      "Enable **GPU** in notebook settings, then Run all.\n",
                      "Solves the LLG equation (same physics mumax3 integrates) with cupy on GPU, else numpy.\n",
                      "Two phase-shifted antennas launch spin waves; patches P1..P8 read out values v1..v8.\n"]}
nb = {
    "cells": [md_cell, code_cell],
    "metadata": {
        "kaggle": {"accelerator": "gpu", "language": "python",
                   "isInternetEnabled": True, "datasetSources": [], "kernelsSources": []},
        "kernels": {"language": "python", "name": "spinwave-interference",
                    "title": "Spin-wave interference (LLG)", "isDraft": False},
        "language_info": {"name": "python", "version": "3.10"},
    },
    "nbformat": 4, "nbformat_minor": 5,
}
json.dump(nb, open("kaggle_spinwave_interference.ipynb", "w"), indent=1)
print("wrote kaggle_spinwave_interference.ipynb")
