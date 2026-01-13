import json
import os

def print_summary(entities, relationships):
    """Prints a terminal summary."""
    print("\n" + "="*40)
    print("      ANALYSIS COMPLETE") 
    print("="*40)
    
    total_files = len(entities)
    total_funcs = sum(len([e for e in ents if e['type'] == 'function']) for ents in entities.values())
    total_calls = len(relationships['calls'])
    
    print(f"Files Scanned: {total_files}")
    print(f"Functions Found: {total_funcs}")
    print(f"Calls Detected: {total_calls}")
    print("="*40 + "\n")

def save_results(entities, relationships, output_dir):
    """Saves results to JSON and Mermaid."""
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 1. Save Raw Data
    with open(output_dir / "analysis.json", "w") as f:
        json.dump({"entities": entities, "relationships": relationships}, f, indent=2)
        
    # 2. Generate Mermaid Diagram (Visual)
    mermaid_code = ["graph TD"]
    
    # Limit to top 50 calls to prevent messy diagrams
    for call in relationships['calls'][:50]:
        # Escape special chars? Simple version:
        sender = call['from']
        receiver = call['to']
        mermaid_code.append(f"    {sender} --> {receiver}")
        
    with open(output_dir / "diagram.mermaid", "w") as f:
        f.write("\n".join(mermaid_code))