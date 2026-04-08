# Git Branch Flow Visualizer

[![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI version](https://badge.fury.io/py/git-branch-graph.svg)](https://badge.fury.io/py/git-branch-graph)
[![GitHub Stars](https://img.shields.io/github/stars/author/git-branch-graph.svg?style=social)](https://github.com/author/git-branch-graph)

## Description

**Git Branch Flow Visualizer** is a lightweight desktop utility designed to map local Git branch relationships and merge history, providing instant clarity to complex workflows. Tailored for team leads, DevOps engineers, and senior developers, it eliminates the cognitive load of tracking intricate branch structures by rendering visual graphs directly from your repository data. Built with Python, NetworkX, and Graphviz, it serves as an essential tool for code hygiene, architectural understanding, and onboarding.

## Features

*   **Visual Workflow Mapping**: Instantly generates directed graphs showing branch ancestors, dependencies, and merge points.
*   **Stale Branch Detection**: Automatically flags branches with no recent activity to assist in cleanup and repository hygiene.
*   **Merge Analysis**: Identifies common merge commits and highlights divergent paths for easier conflict resolution review.
*   **Exportable Visualizations**: Renders static `SVG`, `PNG`, and `PDF` outputs compatible with documentation and reporting tools.
*   **CI/CD Integration**: Provides a CLI interface to export graph data JSON for automated pipeline reporting or custom dashboards.
*   **Local-First Privacy**: All processing occurs locally within your repository; no code or history is uploaded to external servers.
*   **Interactive Desktop UI**: Includes a built-in Tkinter GUI for browsing repositories without command-line interaction.

## Installation

Ensure you have Python 3.8+ installed on your system. You can install the package directly from PyPI:

```bash
pip install git-branch-graph
```

**System Requirements:**
*   Python 3.8 or higher
*   `graphviz` executable installed on the system (e.g., `sudo apt-get install graphviz`)
*   `libgraphviz-dev` (Linux) or Graphviz.app (macOS)

## Quick Start

Once installed, you can visualize a repository's structure immediately. Run the following command in a directory containing a valid Git repository:

```bash
# Generate a visual report and save it as an SVG
git-branch-graph generate ./my-project --output flow.svg --show-stale

# Open the desktop GUI
git-branch-graph gui
```

If you prefer using the Python library programmatically,