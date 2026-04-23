# ♛ N-Queens Visualizer

An interactive web application built with **Streamlit** that visually demonstrates the classic **N-Queens Problem** using a **backtracking algorithm**. Supports four chess piece types, live simulation, and a manual puzzle mode.

---

## 📸 Overview

Place **N chess pieces** on an **N×N chessboard** such that **no two pieces attack each other**. The app finds all valid solutions automatically and lets you explore them — or challenge yourself to find them manually.

---

## ✨ Features

- 🤖 **Simulation Mode** — Watch the backtracking algorithm run live, step by step
- ✍️ **Manual Mode** — Click cells to place pieces and solve the puzzle yourself
- ♟️ **4 Piece Types** — Queen, Bishop, Rook, and Knight (each with correct attack rules)
- ⚡ **Speed Control** — Slow / Medium / Fast / Instant simulation speeds
- 📋 **Solutions Panel** — All solutions listed; click any to display it on the board
- 💡 **Hint & Random** — Auto-solve or load a random valid solution in manual mode
- 🔴 **Conflict Detection** — Real-time highlighting of attacking pieces in manual mode
- 🎉 **Celebration** — Balloon animation when you solve the puzzle manually!

---

## 🧩 Supported Pieces

| Piece    | Symbol | Attack Pattern                        |
|----------|--------|---------------------------------------|
| Queen    | ♛      | Rows, Columns & Diagonals             |
| Bishop   | ♗      | Diagonals only                        |
| Rook     | ♜      | Rows & Columns only                   |
| Knight   | ♞      | L-shaped jumps (2+1 squares)          |

---

## 🚀 Getting Started

### Prerequisites

- Python **3.8+**
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/n-queens-visualizer.git
cd n-queens-visualizer

# Install dependencies
pip install streamlit
```

### Run the App

```bash
python -m streamlit run n_queens_app.py
```

Then open your browser at **http://localhost:8501**

> **Note:** Use `python -m streamlit run` instead of just `streamlit run` if the
> `streamlit` command is not recognized on your system (common on Windows).

---

## 🗂️ Project Structure

```
n-queens-visualizer/
│
├── n_queens_app.py     # Main Streamlit application
└── README.md           # This file
```

---

## 🎮 How to Use

### Simulation Mode

1. Select **Board Size** using the slider (4 to 10)
2. Choose a **Piece Type** from the dropdown
3. Set your preferred **Simulation Speed**
4. Click **🔍 Find All Solutions**
5. Watch the backtracking algorithm in action!
6. Click any solution in the right panel to view it on the board

### Manual Mode

1. Select **Board Size** and **Piece Type**
2. Click any cell on the board to **place a piece**
3. Click again to **remove** it
4. Try to place all **N pieces** with **no conflicts**
5. Use **💡 Hint** to auto-solve or **🔀 Random** for a random solution
6. Click **🗑️ Clear** to start over

**Visual Cues:**
- `·` dot = square is currently under attack
- 🔴 Red piece = this piece is in conflict with another
- 🎉 Balloons = you solved it!

---

## 🧠 Algorithm

The app uses **backtracking** — a depth-first search strategy:

1. Place a piece in the first column at a valid row
2. Move to the next column and repeat
3. If no valid row exists → **backtrack** to the previous column and try the next row
4. Continue until all N columns are filled → **solution found**
5. Backtrack further to discover remaining solutions

This exhaustively finds **all distinct solutions** for the given board size and piece type.

---

## 📊 Known Solution Counts (Queens)

| Board Size | Solutions |
|------------|-----------|
| 4×4        | 2         |
| 5×5        | 10        |
| 6×6        | 4         |
| 7×7        | 40        |
| 8×8        | 92        |
| 9×9        | 352       |
| 10×10      | 724       |

---

## 🛠️ Built With

- [Streamlit](https://streamlit.io/) — Web framework for Python data apps
- Pure Python — Backtracking solver with no external dependencies
- HTML/CSS — Custom board rendering inside Streamlit

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙌 Acknowledgements

- Inspired by the classic **N-Queens puzzle** in computer science education
- Built as part of a **Robotics & Algorithms** coursework project (BCSE421L)
- Backtracking algorithm concept from *Introduction to Algorithms* (CLRS)
