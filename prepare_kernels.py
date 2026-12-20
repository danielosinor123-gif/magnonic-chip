"""Package the Phase-1 sims as Kaggle kernels (notebook + kernel-metadata.json)."""
import json, os, uuid

ROOT = os.path.dirname(os.path.abspath(__file__))
_cred = os.path.expanduser("~/.kaggle/credentials.json")
_user_src = _cred if os.path.exists(_cred) else os.path.expanduser("~/.kaggle/kaggle.json")
user = json.load(open(_user_src))["username"]
print("kaggle user:", user)


def nb(cells):
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "kaggle": {"accelerator": "gpu", "language": "python",
                       "isInternetEnabled": True, "datasetSources": [], "kernelsSources": []},
            "language_info": {"name": "python", "version": "3.10",
                              "mimetype": "text/x-python", "file_extension": ".py"},
        },
        "nbformat": 4, "nbformat_minor": 5,
    }


def code(src_lines):
    return {"cell_type": "code", "id": uuid.uuid4().hex, "execution_count": None,
            "metadata": {}, "outputs": [], "source": src_lines}


def md(text):
    return {"cell_type": "markdown", "id": uuid.uuid4().hex, "metadata": {},
            "source": text.splitlines(keepends=True)}


def write_kernel(folder, nbname, title, slug, cells):
    d = os.path.join(ROOT, folder)
    os.makedirs(d, exist_ok=True)
    json.dump(nb(cells), open(os.path.join(d, nbname), "w"), indent=1)
    meta = {"id": f"{user}/{slug}", "title": title, "code_file": nbname,
            "language": "python", "kernel_type": "notebook", "is_draft": False}
    json.dump(meta, open(os.path.join(d, "kernel-metadata.json"), "w"), indent=1)
    print("kernel ready:", d, "->", meta["id"])


# ---- kernel 1: spin-wave LLG standing-wave readout (numpy fallback if no usable GPU) ----
run_src = open(os.path.join(ROOT, "sim/spinwave/kaggle_run.py")).read().splitlines(keepends=True)
write_kernel("sim/spinwave/kaggle_kernel", "spinwave-interference.ipynb",
             "Spinwave Interference V2", "spinwave-interference-v2",
             [md("# Spin-wave standing-wave readout (LLG)\n"
                 "Two antiphase antennas -> standing spin wave -> patches P1..P8 read distinct signed values.\n"
                 "Uses cupy if a working GPU is present, else numpy (small grid).\n"),
              code(run_src)])

# ---- kernel 2: MEEP optical readout of one patch ----
pr = open(os.path.join(ROOT, "sim/optical/patch_readout.py")).read().splitlines(keepends=True)
write_kernel("sim/optical/kaggle_kernel", "kerr-patch-readout.ipynb",
             "Kerr Patch Readout V3", "kerr-patch-readout-v3",
             [md("# Reflective optical readout of one patch (thin-film Kerr, pure numpy)\n"
                 "m_z=+1 vs -1 -> circular reflectance contrast dR/R (the Kerr signal). No deps.\n"),
              code(["%%writefile patch_readout.py\n"] + pr),
              code(["!python patch_readout.py\n"])])
