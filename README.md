<img width="997" height="696" alt="image" src="https://github.com/user-attachments/assets/41a0ae84-295b-452e-84b1-fb8e79ad4d50" /><div align="center">

# 🧩 Maze LAB

**Watch mazes get built, then watch algorithms solve them.**

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.6.1-00B140)

![Maze LAB demo](assets/demo.gif)

[Features](#-features) • [Quick Start](#-quick-start) • [Controls](#-controls) • [Algorithms](#-algorithms) • [Structure](#-project-structure)

</div>

---

## ✨ Features

- 🏗️ **3 maze generators** and 🔍 **3 pathfinding solvers**, mix and match
- 🎬 **Step-by-step animation** of exploration and the final path
- 🎚️ **Speed sliders** for generation, exploration and path drawing
- ⏭️ **Skip buttons** to jump to the result
- 📊 **Live stats panel**: algorithm, cells explored, path length and solve time
- 📐 **Adjustable maze size**

## 📥 Download

[**Download MazeLab.exe for Windows**](https://github.com/adeebabdullah-tv/MazeLab/releases/latest/download/MazeLab.exe)

No Python needed. Just download and run.

## 🚀 Quick Start

```bash
git clone https://github.com/adeebabdullah-tv/MazeLab.git
cd MazeLab
pip install -r requirements.txt
python main.py
```

## 🕹️ How to Use

```mermaid
flowchart LR
    A[Choose size and algorithms] --> B[Press START]
    B --> C[Maze is generated]
    C --> D[Press ENTER]
    D --> E[Solver explores]
    E --> F[Path is drawn]
```

## ⌨️ Controls

| Input | Action |
|:---:|---|
| `Enter` | Solve the maze (after generation finishes) |
| `Space` / `R` | Generate a new maze |
| `↑` / `↓` | Increase / decrease maze size |
| `M` | Return to the main menu |
| Mouse | Use menu buttons, sliders and skip buttons |

> Drag a slider to the **right** to make that animation faster.

## 🎨 Colour Guide

| Colour | Meaning |
|:---:|---|
| 🟩 | Start |
| 🟥 | End |
| ⬛ | Wall |
| ⬜ | Open passage |
| 🟨 | Explored cell |
| 🟦 | Shortest or found path, and the generator's current position |

## 🧠 Algorithms

### Maze Generation

| Algorithm | How it works | Typical look |
|---|---|---|
| **Randomized DFS** | Carves as far as it can, then backtracks | Long, winding corridors |
| **Randomized Prim** | Grows the maze from random frontier walls | Many short dead ends |
| **Recursive Division** | Splits open space with walls, leaving one gap each time | Long straight walls |

### Pathfinding

| Algorithm | Strategy | Shortest path? |
|---|---|:---:|
| **BFS** | Explores level by level | ✅ |
| **DFS** | Follows one branch deeply before backtracking | ❌ Not guaranteed |
| **A\*** | Prioritises cells using distance travelled + Manhattan distance to the goal | ✅ |

## 📁 Project Structure

```text
MazeLab/
├── main.py                 # Menu, visualizer and controls
├── requirements.txt
├── core/
│   └── algorithm_manager.py   # Registers generators and solvers
├── generation/
│   ├── random_dfs.py
│   ├── random_prim.py
│   └── recursive_division.py
├── algorithms/
│   ├── bfs.py
│   ├── dfs.py
│   ├── astar.py
│   └── dijkstra.py         # Planned
├── experiments/            # Early learning scripts
└── tests/                  # Maze generation and solving script
```

## 🛣️ Roadmap

- [ ] Add Dijkstra's algorithm

---

<div align="center">

Made by [adeebabdullah-tv](https://github.com/adeebabdullah-tv) [haisham-n](https://github.com/haisham-n) [aashik-mohammed](https://github.com/aashiknavaz) • ⭐ Star the repo if you like it!

</div>
