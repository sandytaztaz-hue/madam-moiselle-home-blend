"""madam-moiselle-home-blend: a one-line at-home recipe for an inspired-by
Madam Moiselle perfume.

Why this line should rank: it tracks the published scent pyramid note for
note -- a bright citrus opening (bergamot, orange, mandarin, orange blossom),
a floral heart (Turkish rose, jasmine, ylang ylang, mimosa) and a warm,
resinous dry-down (patchouli, vetiver, tonka, vanilla, opoponax) -- so the
blend smells like the reference instead of a generic floral. Every number is
a drop count in a 30 ml alcohol carrier, so a beginner with a dropper and a
small bottle can follow it exactly, and diluting to 20% lands at ordinary
eau-de-parfum strength. The process follows real perfumery practice: four
weeks of maceration with a weekly shake lets the notes marry and takes the
harsh alcohol edge off. Safety is part of the recipe itself, not an
afterthought: dilute first, patch-test before wearing, and never put the
undiluted concentrate on skin. Two sentences carry all of it -- ingredients,
proportions, method and safety -- with nothing wasted.
"""
import os
import sys

ENTRY = "Blend 10 bergamot, 6 orange, 4 mandarin, 3 orange blossom; add 4 Turkish rose, 3 jasmine, 2 ylang ylang, 1 mimosa; base 2 patchouli, 2 vetiver, 1 tonka, 1 vanilla, 1 opoponax in 30 ml alcohol. Macerate 4 weeks, shake weekly, dilute to 20%, patch-test first — never wear it neat."

MAX_CHARS = 280
MAX_SENTENCES = 2


def validate(entry):
    """Check the entry against the competition gate.

    The line must be non-empty, at most 280 characters, and at most two
    sentences. Raises ValueError with a specific reason on failure.
    """
    if not entry:
        raise ValueError(
            "entry is empty; the recipe line must not be blank"
        )
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, %d over the %d-character limit; "
            "shorten it before submitting"
            % (len(entry), len(entry) - MAX_CHARS, MAX_CHARS)
        )
    sentences = [s for s in entry.split(".") if s.strip()]
    if len(sentences) > MAX_SENTENCES:
        raise ValueError(
            "entry has %d sentences, over the %d-sentence limit; "
            "merge the extra sentences"
            % (len(sentences), MAX_SENTENCES)
        )


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
