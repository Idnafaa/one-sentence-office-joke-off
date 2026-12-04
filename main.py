# The One-Sentence Office Joke-Off — writes a single office-life joke to /output/entry.txt.
# The gate accepts UTF-8 text of 1 to 199 characters, not only whitespace.
import os
from pathlib import Path

# The joke: a performance review asks for "more visibility" at work, and the
# narrator takes the feedback literally — performing for the one audience
# that is always watching, the office security camera, coffee in hand. The
# setup is a real review phrase; the payoff is the deadpan literal reading.
JOKE = (
    "My performance review said I need to be more visible at work, so now I "
    "wave at the security camera every time I walk past it holding coffee."
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")
print(f"wrote {len(JOKE)} chars")
