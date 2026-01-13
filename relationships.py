import ast
from pathlib import Path

def find_relationships(path: Path, entities):
    """Finds function calls across the codebase."""
    calls = []
    
    files = [path] if path.is_file() else list(path.rglob("*.py"))
    
    for file_path in files:
        try:
            content = file_path.read_text(encoding="utf-8")
            tree = ast.parse(content)
            
            # Use our custom visitor to find calls
            visitor = CallVisitor(file_path.name)
            visitor.visit(tree)
            calls.extend(visitor.found_calls)
            
        except Exception:
            pass # Skip errors for demo
            
    return {"calls": calls}

class CallVisitor(ast.NodeVisitor):
    def __init__(self, filename):
        self.filename = filename
        self.scope = []       # The stack of functions we are currently inside
        self.found_calls = []

    def visit_FunctionDef(self, node):
        self.scope.append(node.name) # PUSH: Entering a function
        self.generic_visit(node)     # Visit everything inside
        self.scope.pop()             # POP: Exiting the function

    def visit_Call(self, node):
        if self.scope:
            current_function = self.scope[-1]
            
            # Try to get the name of the function being called
            called_name = None
            if isinstance(node.func, ast.Name): # e.g. my_func()
                called_name = node.func.id
            elif isinstance(node.func, ast.Attribute): # e.g. obj.method()
                called_name = node.func.attr
            
            if called_name:
                self.found_calls.append({
                    "from": current_function,
                    "to": called_name,
                    "file": self.filename
                })
        self.generic_visit(node)