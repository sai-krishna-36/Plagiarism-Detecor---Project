import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.parsers import extract_text
from src.utils import compare_documents, report

def test_txt_files():
    d1 = extract_text("data/samples/doc1.txt")
    d2 = extract_text("data/samples/doc2.txt")

    result = compare_documents(d1, d2)
    print("\n=== Test: doc1 vs doc2 ===")
    print(report(result))
    assert isinstance(result, dict)
    assert "scores" in result
    assert "flags" in result

def test_more_similar():
    d3 = extract_text("data/samples/doc3.txt")
    d4 = extract_text("data/samples/doc4.txt")

    result = compare_documents(d3, d4)
    print("\n=== Test: doc3 vs doc4 ===")
    print(report(result))
    assert result["scores"]["embed"] > 0.5  # should be semantically similar
if __name__ == "__main__":
    test_txt_files()
    test_more_similar()

