"""
Session 2 — the UTF-8 trap.

Run it with:      python utf8_demo.py

This shows you the same file read two ways. One of them is wrong.
Notice that the WRONG one does not crash. It just quietly produces garbage —
which is exactly what makes this bug so hard to spot later.
"""

print("=" * 60)
print("WRONG — reading the file as if it were plain Latin text")
print("=" * 60)

# latin-1 is roughly what Windows falls back to when you don't say otherwise.
with open("knowledge_base.md", "r", encoding="latin-1") as f:
    broken = f.read()

print(broken[:300])

print()
print("=" * 60)
print("RIGHT — telling Python the file is UTF-8")
print("=" * 60)

with open("knowledge_base.md", "r", encoding="utf-8") as f:
    correct = f.read()

print(correct[:300])

print()
print("-" * 60)
print(f"characters read the wrong way : {len(broken)}")
print(f"characters read the right way : {len(correct)}")
print()
print("Same file. Different number of characters. Arabic letters take two")
print("bytes each, so reading them one byte at a time turns each letter")
print("into two wrong symbols.")
print()
print("RULE: every time you open a file in this project, encoding=\"utf-8\".")
