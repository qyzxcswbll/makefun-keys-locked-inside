# The keys speak for themselves: tired, smug, and staying home.
# One sentence only, with a specific place they are hiding.
import os
sentence = "We're not locked in, you're locked out: we're on strike in the fruit bowl next to that dead AA battery you keep meaning to recycle, and we don't negotiate through doors."
print(sentence)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(sentence + "\n")
except OSError:
    pass
