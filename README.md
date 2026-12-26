# Open-Source Calculus I, II & III (Math B6A / B6B / B6C)

**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**Repository:** `shimmeringvoid/calculus`  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0) for text/curriculum | MIT License for Python code

A complete, open-source, three-semester engineering calculus curriculum modernized from the original Bakersfield College online lecture archive and Maple worksheets into **GitHub-ready Markdown**, **SymPy-verified worked exercises**, and **interactive Python Jupyter Notebooks**.

---

## Course Directory Structure

| Semester | Folder | Lectures | Python Labs (`.ipynb`) | Exercises & Solutions |
|---|---|---|---|---|
| **Calculus I (Math B6A)** | [`calculus-1/`](calculus-1/README.md) | Chapters 1–6 | Labs 1–5 (Student + Solution) | Chapters 1–6 |
| **Calculus II (Math B6B)** | [`calculus-2/`](calculus-2/README.md) | Chapters 4, 6, 7, 8 (+ 5.8), 9, 10 | Labs 1–5 (Student + Solution) | Chapters 4, 6, 7, 8 (+ 5.8), 9, 10 |
| **Calculus III (Math B6C)** | [`calculus-3/`](calculus-3/README.md) | Chapters 12–16 | Labs 1–5 (Student + Solution) | Chapters 12–16 |

---

## Local Setup (Ubuntu / Conda)

Create and activate the Conda environment from the root directory:

```bash
conda env create -f environment.yml
conda activate calculus-env
jupyter lab
```
