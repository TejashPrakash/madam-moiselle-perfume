"""Write the Madam Moiselle DIY recipe (candidate 29) to entry.txt.

Contract: $MAKEFUN_OUTPUT_DIR/entry.txt if set, else /output/entry.txt.
Local fallback ./output/entry.txt keeps `python main.py` working anywhere.
Gate: one UTF-8 line, 1-280 characters. Never crashes: bad paths are skipped.
"""
import os
from pathlib import Path

LINE = (
    "Madam Moiselle DIY, 30ml: top 2ml ea orange, mandarin, bergamot, "
    "orange blossom; heart 1ml ea Turkish rose, jasmine, ylang ylang, mimosa; "
    "base 0.5ml ea patchouli, white musk, vanilla, vetiver, tonka, opoponax; "
    "in ethanol, macerate 14d dark, shake daily. Patch-test; flammable."
)


def candidate_paths() -> list[Path]:
    paths: list[Path] = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env:
        paths.append(Path(env) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("output") / "entry.txt")
    return paths


def main() -> None:
    # Self-check (no assert: cannot be disabled, never raises).
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 280:
        return
    data = LINE + "\n"  # newline="\n" below pins LF-only bytes on any OS.
    targets = candidate_paths() + [Path("entry.txt")]
    for path in targets:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(data, encoding="utf-8", newline="\n")
            if path.read_text(encoding="utf-8") == data:  # readback check
                return
        except OSError:
            continue


if __name__ == "__main__":
    main()
