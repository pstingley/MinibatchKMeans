# MinibatchKMeans

**Author:** Patrick Stingley  
**Repo:** MinibatchKMeans

---

## Overview

This repository provides an implementation and demonstration of **MiniBatch KMeans clustering** applied to synthetic data, as well as a utility script to streamline creating and initializing a new GitHub repository (with a generated README) for your projects.

---

## What is This?

- **MinibatchKMeans.py**: Demonstrates unsupervised learning using the MiniBatch KMeans algorithm, clustering and visualizing synthetic data with efficient partial fitting (minibatch) for large datasets.
- **create_github_repo.py**: Automates initializing a local folder as a GitHub repository, handling large files, authenticating with the GitHub CLI, and writing a summary README using OpenAI's GPT.

---

## Simple Explanation

- **MiniBatch KMeans Clustering:**  
  Finds groups (“clusters”) in data, even when data is large, by working in small batches at a time for speed and scalability. Visualizes the results, color-coding each cluster.
- **Repo Creation Utility:**  
  Quickly prepares your project for GitHub, safely ignores very large files, generates a professional README (describing each code file), commits your work, and pushes to a new or existing GitHub repository.

---

## Usage Ideas

- Use the clustering script (*MinibatchKMeans.py*) to:
  - Experiment with unsupervised learning.
  - Test or illustrate cluster analysis on synthetic or real datasets.
  - Learn or teach basics of scalable KMeans.
- Use the GitHub automation script (*create_github_repo.py*) to quickly bootstrap any new Python project repository with built-in README generation.

---

## Repository Files

### MinibatchKMeans.py

- **Purpose:** An example script for clustering synthetic data using MiniBatch KMeans.
- **Key Steps:**
  - Generates synthetic 2-D data (“blobs”) with known cluster centers.
  - Fits a MiniBatchKMeans model (`sklearn`) to this data using 4 clusters.
  - Visualizes the results: each point colored by cluster assignment, centers marked distinctly.
  - Prints out the coordinates of discovered cluster centers.
- **Intended Use:** Useful for understanding how clustering works visually and practically, with code ready to adapt for your own datasets.

---

### create_github_repo.py

- **Purpose:** Automates taking the current folder and turning it into a properly initialized GitHub repo with a generated README and proper file handling.
- **Key Features:**
  - Installs the OpenAI Python library if missing (for README generation).
  - Checks that GitHub CLI (`gh`) is installed and authenticated.
  - Scans the project for large files (warns >50MB, auto-ignores >100MB in `.gitignore`).
  - Calls OpenAI’s API to draft a README based on present Python files, summarizing their purpose and content.
  - Initializes a git repository, sets up main branch, and creates or links to a GitHub repo.
  - Adds, commits, and pushes all files to GitHub.
- **Intended Use:** Perfect for quickly initializing and documenting new projects for publishing on GitHub in a responsible way.

---

## Requirements

- **MinibatchKMeans.py:**  
  - Python 3.x
  - `numpy`, `matplotlib`, `scikit-learn`
- **create_github_repo.py:**  
  - Python 3.x
  - `openai` Python package (installs if missing)
  - GitHub CLI (`gh`) installed and authenticated
  - git

---

## Getting Started

### Running the Clustering Demo

```bash
python MinibatchKMeans.py
# This displays a cluster plot and prints the cluster centers.
```

### Automating GitHub Repo Creation

```bash
python create_github_repo.py
# Follows prompts to name your repo, set visibility, generates README, and pushes to GitHub.
```
> **Note:** Ensure GitHub CLI (`gh`) is installed and you're authenticated (`gh auth login`).

---

## File Summary

| File Name               | Purpose                                                         |
|-------------------------|-----------------------------------------------------------------|
| MinibatchKMeans.py      | Demonstrates MiniBatch KMeans clustering and visualization.     |
| create_github_repo.py   | Automates project repo init, large file handling, and README.   |

---

## License

This repository is provided for educational and demonstration purposes.

---

## Author

Patrick Stingley

---

**Happy clustering and coding!**