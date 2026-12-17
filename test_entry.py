import os, subprocess, tempfile
from main import TEXT

def test_gate_and_rubric():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    for term in ["Mahogany Teakwood", "inspired-by", "rich mahogany 6 g",
                 "black teakwood 5 g", "dark oak 4 g", "frosted lavender 3 g",
                 "180 g", "18 g", "CD-10", "2 g", "75°C", "65°C",
                 "55-60°C", "Cure 10 days", "Safety:", "5 mm"]:
        assert term in TEXT, term
    assert 6 + 5 + 4 + 3 == 18 and 180 + 18 == 198
    assert abs(18 / 180 - 0.10) < 1e-9
    with tempfile.TemporaryDirectory() as d:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=d)
        subprocess.run(["python3", "main.py"], check=True, env=env,
                       cwd=os.path.dirname(os.path.abspath(__file__)))
        got = open(os.path.join(d, "entry.txt"), encoding="utf-8").read()
        assert got == TEXT

if __name__ == "__main__":
    test_gate_and_rubric()
    print("chars", len(TEXT), "bytes", len(TEXT.encode()))
    print("all checks pass")
