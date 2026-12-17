from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text()
paths = sorted(root.glob("skills/*/SKILL.md"))
assert paths, "No skills found"
listed = set(re.findall(r"\]\(skills/([^/]+)/SKILL\.md\)", readme))
assert listed == {p.parent.name for p in paths}, "README and skills disagree"
for path in paths:
    match = re.fullmatch(r"---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n(.*)", path.read_text(), re.S)
    assert match, f"Bad frontmatter: {path}"
    name, description, body = match.groups()
    assert name == path.parent.name, path
    assert 0 < len(json.loads(description)) <= 1024, path
    assert "## Fictional check" in body, path
print(f"Verified {len(paths)} skill packages, index entries and example sections")
