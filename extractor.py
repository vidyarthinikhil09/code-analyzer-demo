import ast
from pathlib import Path

def extract_entities_from_directory(path: Path, verbose: bool = False):
    """Scans a directory for Python files and extracts entities."""
    all_entities = {}
    
    # Find all .py files
    files = [path] if path.is_file() else list(path.rglob("*.py"))
    
    for file_path in files:
        try:
            # Parse the file
            content = file_path.read_text(encoding="utf-8")
            tree = ast.parse(content)
            
            file_entities = []
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    file_entities.append({
                        "type": "function",
                        "name": node.name,
                        "line": node.lineno,
                        # TODO: OWN TOUCH - Add "args_count": len(node.args.args) here
                    })
                elif isinstance(node, ast.ClassDef):
                    file_entities.append({
                        "type": "class",
                        "name": node.name,
                        "line": node.lineno,
                        "methods": [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                    })
            
            if file_entities:
                rel_path = str(file_path.relative_to(path.parent)) if not path.is_file() else file_path.name
                all_entities[rel_path] = file_entities
                
        except Exception as e:
            if verbose: print(f"Skipping {file_path}: {e}")
            
    return all_entities