# Code Analyzer - Internship Demo

> **Project:** A static analysis tool for ERPNext/Python that visualizes code dependencies and structure.
> **Goal:** To move beyond simple text searching and understand code *structure* using Abstract Syntax Trees (AST).

---

## 🚀 The Challenge: "How do we understand code?"
As a developer, I realized that reading code line-by-line is slow. I wanted a tool that could answer high-level questions like:
* *Which functions are the most important?*
* *Who is calling `validate()`?*
* *How is this module structured?*

My first instinct was to use **Regex**, but I quickly found it couldn't handle nested functions or complex classes. I learned that the solution was **AST (Abstract Syntax Tree)**—treating code as a tree structure rather than a flat string.

---

## 🛠️ What This Tool Does
This tool parses Python source code to extract insights:
1.  **Entity Extraction:** Identifies all classes and functions without executing the code.
2.  **Dependency Mapping:** Tracks function calls to build a "Call Graph" (Who calls Whom).
3.  **Visualization:** Generates a Mermaid.js diagram to visually represent code relationships.

---

## ⚙️ How It Works (My Learning Journey)
Building this tool taught me three key concepts:

### 1. Parsing with AST
Instead of regex, I used Python's `ast` module.
* `ast.parse()` converts the code into a tree.
* `ast.walk()` lets me visit every node (FunctionDef, ClassDef).

### 2. Tracking Scope (The Hard Part)
Finding a function call is easy, but knowing *who made the call* is hard.
* **Problem:** When I see `calculate_total()`, I need to know if I'm inside `invoice.validate()` or `invoice.save()`.
* **Solution:** I implemented a **Stack Data Structure**.
    * *Push* the function name when entering a definition.
    * *Pop* the name when exiting.
    * The top of the stack is always the current "Caller".

### 3. Visualizing Data
Raw JSON data is hard to read. I wrote a generator that converts these relationships into **Mermaid** syntax, allowing for instant diagrams in GitHub or Notion.

---

## 📦 Installation & Usage

### 1. Setup
Clone the repository:
```bash
git clone [https://github.com/vidyarthinikhil09/code-analyzer-demo.git](https://github.com/vidyarthinikhil09/code-analyzer-demo.git)
cd code-analyzer-demo
