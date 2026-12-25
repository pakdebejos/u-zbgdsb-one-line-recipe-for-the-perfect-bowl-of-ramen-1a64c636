"""Peanut-Butter Tonkotsu Body: one-line entry for make.fun.

The program writes exactly one line - a one-sentence ramen recipe with a peanut-butter tonkotsu trick - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 197 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = 'Fry garlic and ginger in sesame oil, add water, soy, miso and a stock cube, simmer 5 min, cook fresh noodles 90 sec in it, top with jammy egg and scallions, stir in peanut butter for tonkotsu body.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
