"""Save the Oversalted Soup — make.fun revision entry.

A program that writes one practical rescue plan for a full pot of
oversalted vegetable soup to /output/entry.txt: plain English, exactly
120 words, clear numbered steps with real amounts and times, using only
things found in a normal kitchen, plus a single line on why the fix
works. No brands, no links. Stdlib only, deterministic.

Revision of the first entry (potatoes + rice + lemon): this plan leads
with dilution, adds fresh vegetables for bulk, and rebalances flavour
with tomatoes, cream, butter, lemon and sugar, with a taste-check loop.
"""

import os

PLAN = """1. Taste one spoonful, then keep the pot at a simmer.
2. Ladle out two cups of broth into a jug and save it; throw nothing away.
3. Pour in two cups of boiling water and stir — the salt in every spoonful drops by a quarter.
4. Add one diced carrot, one diced onion and one celery stalk, then simmer ten minutes until tender; stir in half a cup of tinned chopped tomatoes, a splash of cream and a knob of butter.
5. Squeeze in half a lemon and a pinch of sugar, taste again, and serve hot with crusty bread.
Diluting the broth cuts the salt in every spoonful, while vegetables, tomatoes, cream and lemon rebalance the flavour.
"""


def main():
    words = PLAN.split()
    assert len(words) == 120, f"plan is {len(words)} words, not exactly 120"
    assert 1 <= len(PLAN) <= 780, f"plan is {len(PLAN)} chars, outside the 1-780 gate"
    lines = PLAN.strip().split("\n")
    assert len(lines) == 6, f"plan has {len(lines)} lines, expected 5 steps + 1 why-line"
    for i, line in enumerate(lines[:5], start=1):
        assert line.startswith(f"{i}. "), f"step {i} is not numbered: {line[:40]!r}"
    assert lines[5].startswith("Diluting"), "final line must explain why the fix works"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
