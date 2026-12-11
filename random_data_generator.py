#!/usr/bin/env python3
"""Random Data Generator - generate realistic synthetic datasets as CSV.
Usage: python3 random_data_generator.py 10
       python3 random_data_generator.py 5 --seed 7 --out data.csv
       python3 random_data_generator.py        (runs a built-in demo)
"""
import csv
import random
import sys

FIRST_NAMES = ["Aarav", "Diya", "Kabir", "Meera", "Arjun", "Ananya", "Rohan", "Isha",
               "Vikram", "Priya", "Aditya", "Sana", "Nikhil", "Tara", "Dev", "Riya"]
LAST_NAMES = ["Sharma", "Patel", "Singh", "Kumar", "Gupta", "Mehta", "Joshi", "Nair"]
CITIES = ["Mumbai", "Delhi", "Jaipur", "Udaipur", "Indore", "Pune", "Kolkata", "Chennai"]
DEPARTMENTS = ["Engineering", "Design", "Marketing", "Sales", "Finance", "Support"]


def generate_row(rng):
    return {
        "id": rng.randint(1000, 9999),
        "name": f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}",
        "age": rng.randint(18, 65),
        "city": rng.choice(CITIES),
        "department": rng.choice(DEPARTMENTS),
        "salary": rng.randint(25000, 120000),
        "score": round(rng.uniform(0, 100), 1),
    }


def generate(n, rng):
    return [generate_row(rng) for _ in range(n)]


def main():
    args = sys.argv[1:]
    n = 5
    out = None
    rng = random.Random()
    if "--seed" in args:
        try:
            rng.seed(int(args[args.index("--seed") + 1]))
        except (ValueError, IndexError):
            print("Error: --seed needs an integer.", file=sys.stderr)
            sys.exit(1)
    if "--out" in args:
        try:
            out = args[args.index("--out") + 1]
        except IndexError:
            print("Error: --out needs a filename.", file=sys.stderr)
            sys.exit(1)
    positional = [a for a in args if not a.startswith("--") and a not in
                  ([str(args[args.index("--seed") + 1])] if "--seed" in args else []) and
                  a != (out or "")]
    if positional:
        try:
            n = int(positional[0])
        except ValueError:
            print(f"Error: row count must be an integer, got {positional[0]!r}", file=sys.stderr)
            sys.exit(1)
    if not args:
        print("Random Data Generator - demo (5 rows, seed 42)")
        print("=" * 40)
        rng.seed(42)
    rows = generate(n, rng)
    fields = ["id", "name", "age", "city", "department", "salary", "score"]
    if out:
        with open(out, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        print(f"Wrote {n} rows to {out}")
    else:
        print(",".join(fields))
        for row in rows:
            print(",".join(str(row[field]) for field in fields))


if __name__ == "__main__":
    main()
