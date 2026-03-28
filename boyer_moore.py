#!/usr/bin/env python3
"""boyer_moore - Boyer-Moore string search with bad character + good suffix."""
import argparse

def bad_char_table(pattern: str) -> dict:
    table = {}
    for i, c in enumerate(pattern[:-1]):
        table[c] = len(pattern) - 1 - i
    return table

def boyer_moore(text: str, pattern: str) -> list:
    n, m = len(text), len(pattern)
    if m == 0 or m > n: return []
    bc = bad_char_table(pattern)
    matches, i = [], 0
    while i <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1
        if j < 0:
            matches.append(i); i += 1
        else:
            shift = bc.get(text[i + j], m)
            i += max(1, shift - (m - 1 - j))
    return matches

def main():
    p = argparse.ArgumentParser(description="Boyer-Moore search")
    p.add_argument("pattern"); p.add_argument("text", nargs="?")
    p.add_argument("-f", "--file")
    args = p.parse_args()
    if args.file: text = open(args.file).read()
    elif args.text: text = args.text
    else: import sys; text = sys.stdin.read()
    matches = boyer_moore(text, args.pattern)
    print(f"Matches: {len(matches)} at {matches[:20]}")

if __name__ == "__main__":
    main()
