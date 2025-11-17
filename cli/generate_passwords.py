#!/usr/bin/env python3
import argparse
import math
import sys
from datetime import datetime
from typing import Dict, List, Tuple, Set

from rich.console import Console
from rich.table import Table
from rich import box
from rich.theme import Theme


theme = Theme({
    "weak": "bold red",
    "medium": "bold yellow",
    "strong": "bold green",
    "category": "cyan",
    "note": "dim",
})
console = Console(theme=theme)


def entropy_bits(pw: str) -> float:
    """Estimate entropy as length * log2(character pool size) based on character classes present."""
    if not pw:
        return 0.0
    pool = 0
    lowers = any(c.islower() for c in pw)
    uppers = any(c.isupper() for c in pw)
    digits = any(c.isdigit() for c in pw)
    symbols_set = set(" !\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")
    symbols = any(c in symbols_set for c in pw)

    if lowers:
        pool += 26
    if uppers:
        pool += 26
    if digits:
        pool += 10
    if symbols:
        # Typical ASCII symbols range
        pool += len(symbols_set)

    pool = max(pool, 1)
    return len(pw) * math.log2(pool)


def strength_label(bits: float) -> str:
    if bits < 40:
        return "weak"
    if bits < 60:
        return "medium"
    return "strong"


def case_variations(base: str) -> List[str]:
    variants = {
        base.lower(),
        base.upper(),
        base.capitalize(),
    }
    # Alternating case (start lower)
    alt1 = ''.join(c.lower() if i % 2 == 0 else c.upper() for i, c in enumerate(base))
    # Alternating case (start upper)
    alt2 = ''.join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(base))
    variants.update([alt1, alt2])
    return list(variants)


# Removed: LEET_MAP (leet feature deprecated)


# Removed: leet_variations and LEET_MAP (feature deprecated)


def common_appendages(base: str) -> List[str]:
    year = datetime.now().year
    years = [str(y) for y in range(year - 3, year + 1)]
    tails = ['!', '!!', '@', '#', '$', '*', '123', '321', '007'] + years
    prefixes = ['',]
    res = []
    for t in tails:
        res.append(base + t)
        res.append(base + t + '!')
    for t in tails[:4]:
        res.append(t + base)
    return list(dict.fromkeys(res))


# Removed: keyboard_neighbors and KEY_NEIGHBORS (feature deprecated)


# Removed: insertion_deletion (feature deprecated)


def categorize(base: str, limit: int) -> Dict[str, List[Tuple[str, float, str]]]:
    cats: Dict[str, List[Tuple[str, float, str]]] = {}

    def bundle(name: str, items: List[str]):
        unique = list(dict.fromkeys(items))[:limit]
        cats[name] = [(v, entropy_bits(v), strength_label(entropy_bits(v))) for v in unique]

    bundle("Case Variations", case_variations(base))
    bundle("Common Appendages", common_appendages(base))
    return cats


def print_categories(base: str, cats: Dict[str, List[Tuple[str, float, str]]]):
    base_bits = entropy_bits(base)
    base_strength = strength_label(base_bits)
    console.print(f"Base password: [category]{base}[/category]  Entropy: {base_bits:.2f} bits  Strength: [{base_strength}]{base_strength.upper()}[/{base_strength}]\n")
    if len(base) < 12 or base_strength == "weak":
        console.print("[weak]Warning: Base password appears weak. Consider increasing length and complexity.[/weak]")
    console.print("")

    for name, entries in cats.items():
        table = Table(title=name, box=box.MINIMAL_DOUBLE_HEAD, header_style="bold", show_lines=False)
        table.add_column("Variation", style="white")
        table.add_column("Entropy (bits)", justify="right")
        table.add_column("Strength")
        for v, bits, st in entries:
            table.add_row(v, f"{bits:.2f}", f"[{st}]{st.upper()}[/{st}]")
        console.print(table)
        console.print("")


def save_results(path: str, base: str, cats: Dict[str, List[Tuple[str, float, str]]]):
    # Explicit save only; no implicit logging.
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"Base: {base}\n")
        f.write(f"Entropy: {entropy_bits(base):.2f} bits\n")
        for name, entries in cats.items():
            f.write(f"\n== {name} ==\n")
            for v, bits, st in entries:
                f.write(f"{v}\t{bits:.2f} bits\t{st}\n")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Advanced password mutation and generation tool")
    parser.add_argument("--password", "-p", help="Base password (omit to be prompted interactively)")
    parser.add_argument("--max-per-category", "-m", type=int, default=100, help="Maximum variations per category")
    parser.add_argument("--save", "-s", help="Path to save results (text file)")
    return parser.parse_args()


def main():
    args = parse_args()
    base = args.password
    if not base:
        console.print("Enter base password (input not stored):", style="note")
        try:
            base = input("> ")
        except KeyboardInterrupt:
            console.print("\n[weak]Cancelled.[/weak]")
            sys.exit(1)
    if not base:
        console.print("[weak]Empty base password not allowed.[/weak]")
        sys.exit(1)

    cats = categorize(base, args.max_per_category)
    print_categories(base, cats)

    if args.save:
        save_results(args.save, base, cats)
        console.print(f"[strong]Saved results to[/strong] {args.save}")
    else:
        console.print("Save results to a file? (y/N)", style="note")
        ans = input("> ").strip().lower()
        if ans == 'y':
            console.print("Enter output file path:", style="note")
            path = input("> ").strip()
            if path:
                save_results(path, base, cats)
                console.print(f"[strong]Saved results to[/strong] {path}")


if __name__ == "__main__":
    main()
