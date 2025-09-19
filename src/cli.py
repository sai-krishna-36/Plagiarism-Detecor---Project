# cli.py - CLI entrypoint 
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import sys
from src.parsers import extract_text
from src.utils import compare_documents, report

def main():
    if len(sys.argv) != 3:
        print("Usage: python src/cli.py <file1> <file2>")
        sys.exit(1)

    file1, file2 = sys.argv[1], sys.argv[2]

    # extract text
    text1 = extract_text(file1)
    text2 = extract_text(file2)

    # compare
    result = compare_documents(text1, text2)

    # report
    print("\nPlagiarism Report")
    print("=" * 40)
    print(f"File 1: {file1}")
    print(f"File 2: {file2}")
    print("-" * 40)
    print(report(result))
    print("=" * 40)

if __name__ == "__main__":
    main()