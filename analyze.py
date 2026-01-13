import argparse
import sys
from pathlib import Path
from extractor import extract_entities_from_directory
from relationships import find_relationships
from output import print_summary, save_results

def main():
    # 1. Setup arguments
    parser = argparse.ArgumentParser(description="Analyze Python code structure")
    parser.add_argument("path", help="Path to Python file or directory")
    parser.add_argument("--output", "-o", default="./output", help="Output directory")
    parser.add_argument("--verbose", "-v", action="store_true", help="Show details")
    args = parser.parse_args()

    input_path = Path(args.path)
    if not input_path.exists():
        print(f"Error: {input_path} does not exist.")
        sys.exit(1)

    # 2. Extract Entities (Classes/Functions)
    if args.verbose:
        print(f"Reading files in {input_path}...")
    entities = extract_entities_from_directory(input_path, args.verbose)

    # 3. Find Relationships (Calls)
    if args.verbose:
        print("Mapping relationships...")
    relationships = find_relationships(input_path, entities)

    # 4. Output Results
    print_summary(entities, relationships)
    save_results(entities, relationships, Path(args.output))
    print(f"\nAnalysis complete. Results saved to {args.output}/")

if __name__ == "__main__":
    main()