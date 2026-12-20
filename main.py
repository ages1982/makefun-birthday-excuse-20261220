import os
ENTRY = "I didn't forget your birthday — I remembered it so hard last year that my brain filed this year's under 'already handled.'"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(os.path.join(out, "entry.txt"), 0o644)
except OSError:
    pass
print(ENTRY)
