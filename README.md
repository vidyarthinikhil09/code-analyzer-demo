# Code Analyzer Demo

> **Internship Project:** A static analysis tool built to understand the structure of Python codebases (ERPNext/Frappe) by visualizing function calls and dependencies.

---

## 🚀 What This Tool Does
This tool scans a directory of Python code and generates a "map" of how the code works. Instead of just reading text, it parses the **Abstract Syntax Tree (AST)** to understand:
1.  **Entities:** Finds all classes and functions.
2.  **Relationships:** Tracks "who calls whom" (Call Graph).
3.  **Visuals:** Generates a Mermaid.js diagram to visualize dependencies.

## 🛠️ Installation & Usage

### 1. Clone the repository
```bash
git clone [https://github.com/vidyarthinikhil09/code-analyzer-demo.git](https://github.com/vidyarthinikhil09/code-analyzer-demo.git)
cd code-analyzer-demo
