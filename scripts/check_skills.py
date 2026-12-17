from hashlib import sha256
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
expected = dict(line.split("  ", 1)[::-1] for line in (root / "SKILL-SHA256SUMS").read_text().splitlines())
actual = {p.relative_to(root).as_posix() for p in (root / "skills").rglob("*") if p.is_file()}
assert actual == set(expected), "Skill file inventory mismatch"
for name, digest in expected.items():
    assert sha256((root / name).read_bytes()).hexdigest() == digest, name
skills = {p.split("/")[1] for p in expected if p.endswith("/SKILL.md")}
assert skills == set(re.findall(r"\]\(skills/([^/]+)/SKILL\.md\)", (root / "README.md").read_text()))
for name in skills:
    assert f"\nname: {name}\n" in (root / "skills" / name / "SKILL.md").read_text()
print(f"Verified {len(skills)} original skills and {len(expected)} file checksums")
