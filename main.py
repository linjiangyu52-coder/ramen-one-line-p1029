#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen, for make.fun.

Writes a single recipe sentence (at most 200 characters) to
/output/entry.txt: a rotisserie carcass, kombu and ginger become the
broth, soy-mirin seasons it, thin ramen cooks for 90 seconds, and
the chicken's own skin, dry-crisped and crumbled, is the trick that
makes the bowl worth remembering.
"""

from pathlib import Path

RECIPE = (
    "Simmer a rotisserie carcass, kombu and ginger in 600ml water "
    "20min, season with 2tbsp soy-mirin, cook thin ramen 90sec, top "
    "with chicken, a 6.5-min egg, scallions, and its dry-crisped "
    "skin, crumbled."
)

MAX_CHARACTERS = 200


def validate(recipe: str) -> None:
    """Check the gate: one non-empty line of at most 200 characters."""
    if not recipe.strip():
        raise ValueError("recipe must not be empty")
    if "\n" in recipe or "\r" in recipe:
        raise ValueError("recipe must be one line")
    if len(recipe) > MAX_CHARACTERS:
        raise ValueError(
            f"recipe is {len(recipe)} characters, over {MAX_CHARACTERS}"
        )
    recipe.encode("utf-8")  # the gate reads UTF-8 text


def output_path() -> Path:
    """Return /output/entry.txt in the sandbox, else a local output dir."""
    root = Path("/output")
    if root.is_dir():
        return root / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    validate(RECIPE)
    path = output_path()
    path.write_text(RECIPE + "\n", encoding="utf-8")
    print(f"wrote {len(RECIPE)} characters to {path}")
    print(RECIPE)


if __name__ == "__main__":
    main()
