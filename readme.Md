Markdown
# 📊 Smart Student Performance Analyzer

An advanced **Command Line Interface (CLI)** performance monitoring application built using Python and **NumPy**. This application allows teachers or administrators to input student marks, store them persistently, and generate instant statistical insights such as highest/lowest marks per subject and overall student rankings.

---

## ✨ Features

1. **Persistent Data Storage:** Safely creates and manages student records in numeric text sheets using NumPy's optimized formatting.
2. **Automated Input Validation:** Includes custom validation logic via `lambda` expressions to block entry of invalid marks (>100) and prevent corrupted logs.
3. **Subject-Wise Analytics:** Instantly calculates the highest and lowest scores for each subject using fast array manipulations (`.max()` and `.min()`).
4. **Overall Rank Tracking:** Computes individual student averages across all subjects using `np.argmax` and `np.argmin` to extract top-performing and lowest-performing students instantaneously.
5. **Interactive Multi-Level CLI Menu:** Clean, loop-driven navigation terminal allowing administrative tasks to be completed without restarting the script.

---

## 📂 Project Structure

```text
Smart-Student-Analyzer/
│
├── main.py                          # User Interface (Nested CLI Systems)
├── student_performance_analyzer.py  # Matrix Computations & Core Classes
└── [Generated_Data_Files].txt       # Saved records containing structured matrices
🛠️ Requirements
You will need Python 3.x along with the NumPy library to run this script.

Bash
pip install numpy
🚀 How to Run
Navigate to the project directory:

Bash
cd Smart-Student-Analyzer
Launch the dashboard interface:

Bash
python main.py
🎯 Project Highlights
Developer Profile: Designed and written by a 17-year-old 11th-grade student.

Algorithm Optimization: Avoids nested raw loops for mathematical operations, choosing vectorized NumPy properties instead to maximize parsing speed.

Developed with 💖 using Python & NumPy.