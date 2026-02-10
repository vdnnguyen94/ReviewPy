"""
Python Practice Pack: HASH (dict/Counter), STACK, and SORTED DICTIONARIES

How to use (2 options)
----------------------
Option A) Run with NO input (recommended for learning):
    python practice_pack.py
It will run ALL demos using built-in sample inputs and print outputs.

Option B) Run a specific demo with STDIN (exam-like):
    echo "<DEMO_NAME> <...demo input...>" | python practice_pack.py

Available DEMO_NAME values:
    HASH_FREQ
    HASH_TWO_SUM
    HASH_GROUP_ANAGRAMS
    STACK_VALID_PARENS
    STACK_NEXT_GREATER
    STACK_SIMPLIFY_PATH
    SORT_BY_KEY
    SORT_BY_VALUE
    SORT_TOPK_FREQ

---------------------------------------------------------------------------
CATEGORY 1) HASH (dict / Counter)
---------------------------------------------------------------------------

(1) HASH_FREQ - Count frequencies of integers
Input (STDIN):
    HASH_FREQ
    8
    4 2 4 3 2 4 9 2
Expected Output:
    2 3
    3 1
    4 3
    9 1
What this does:
    Counts how many times each number appears. Prints in ascending key order.

(2) HASH_TWO_SUM - Two Sum (return indices)
Input:
    HASH_TWO_SUM
    6
    2 7 11 15 1 8
    9
Expected Output:
    0 1
What this does:
    Finds two indices i, j such that arr[i] + arr[j] = target. Uses a hash map.

(3) HASH_GROUP_ANAGRAMS - Group words that are anagrams
Input:
    HASH_GROUP_ANAGRAMS
    6
    eat tea tan ate nat bat
Expected Output (group order may vary, but each group’s content should match):
    ate eat tea
    nat tan
    bat
What this does:
    Words are anagrams if they have the same letter counts. We hash by a signature.

---------------------------------------------------------------------------
CATEGORY 2) STACK
---------------------------------------------------------------------------

(1) STACK_VALID_PARENS - Valid parentheses
Input:
    STACK_VALID_PARENS
    ({[]})
Expected Output:
    True
Input:
    STACK_VALID_PARENS
    ([)]
Expected Output:
    False
What this does:
    Uses stack to ensure brackets are properly nested/closed.

(2) STACK_NEXT_GREATER - Next Greater Element to the right
Input:
    STACK_NEXT_GREATER
    5
    2 1 2 4 3
Expected Output:
    4 2 4 -1 -1
What this does:
    For each element, find the next element to its right that is bigger. Monotonic stack.

(3) STACK_SIMPLIFY_PATH - Simplify Unix path
Input:
    STACK_SIMPLIFY_PATH
    /a/./b/../../c/
Expected Output:
    /c
What this does:
    Stack keeps directories. ".." pops, "." ignored.

---------------------------------------------------------------------------
CATEGORY 3) SORTED DICTIONARY (by key / by value)
---------------------------------------------------------------------------

(1) SORT_BY_KEY - Print dictionary items sorted by key
Input:
    SORT_BY_KEY
    4
    bob 10
    alice 12
    dan 7
    carl 7
Expected Output:
    alice 12
    bob 10
    carl 7
    dan 7
What this does:
    Sorts by key alphabetically.

(2) SORT_BY_VALUE - Print dictionary items sorted by value then key
Input:
    SORT_BY_VALUE
    4
    bob 10
    alice 12
    dan 7
    carl 7
Expected Output:
    carl 7
    dan 7
    bob 10
    alice 12
What this does:
    Sort by value ASC; tie-break by key ASC.

(3) SORT_TOPK_FREQ - Top K frequent numbers (tie-break: smaller number first)
Input:
    SORT_TOPK_FREQ
    10
    1 1 1 2 2 3 3 3 4 5
    2
Expected Output:
    1 3
    3 3
What this does:
    Count frequencies, then sort by (freq DESC, value ASC) and print top K pairs.
"""

from __future__ import annotations
import sys
from collections import Counter, defaultdict
from typing import List, Tuple, Dict


# =========================
# Helpers (parsing/printing)
# =========================

def _read_all_lines() -> List[str]:
    data = sys.stdin.read()
    if not data:
        return []
    return data.splitlines()

def _print_lines(lines: List[str]) -> None:
    sys.stdout.write("\n".join(lines))
    if lines:
        sys.stdout.write("\n")


# =========================
# HASH (dict / Counter) demos
# =========================

def hash_freq(arr: List[int]) -> List[str]:
    """
    Count frequency of integers.
    Returns lines "value count" sorted by value ASC.
    """
    counts = Counter(arr)
    out = []
    for x in sorted(counts):
        out.append(f"{x} {counts[x]}")
    return out

def hash_two_sum(arr: List[int], target: int) -> str:
    """
    Two Sum: return "i j" indices where arr[i] + arr[j] == target.
    If no solution, return "-1 -1".

    Hash idea:
        keep map: needed_value -> index
        or map: seen_value -> index
    """
    seen: Dict[int, int] = {}
    for i, v in enumerate(arr):
        need = target - v
        if need in seen:
            return f"{seen[need]} {i}"
        seen[v] = i
    return "-1 -1"

def hash_group_anagrams(words: List[str]) -> List[str]:
    """
    Group anagrams using a hash key.
    Key technique:
        signature = tuple(sorted(word)) OR 26-letter counts tuple
    Here: use sorted letters (simple).
    """
    groups: Dict[Tuple[str, ...], List[str]] = defaultdict(list)
    for w in words:
        key = tuple(sorted(w))
        groups[key].append(w)

    # For stable output in learning: sort each group and sort groups by first word
    normalized = [sorted(g) for g in groups.values()]
    normalized.sort(key=lambda g: g[0] if g else "")
    return [" ".join(g) for g in normalized]


# =========================
# STACK demos
# =========================

def stack_valid_parens(s: str) -> str:
    """
    Valid parentheses/brackets using a stack.
    """
    match = {")": "(", "]": "[", "}": "{"}
    opens = set(match.values())
    stack: List[str] = []

    for ch in s.strip():
        if ch in opens:
            stack.append(ch)
        elif ch in match:
            if not stack or stack.pop() != match[ch]:
                return "False"
        else:
            # ignore non-bracket chars (optional; depends on problem)
            continue

    return "True" if not stack else "False"

def stack_next_greater(arr: List[int]) -> List[int]:
    """
    Next greater element to the right (monotonic stack of indices).

    Idea:
        stack holds indices of decreasing values.
        when a bigger value arrives, it is the "next greater" for all popped indices.
    """
    n = len(arr)
    ans = [-1] * n
    stack: List[int] = []  # indices

    for i, v in enumerate(arr):
        while stack and arr[stack[-1]] < v:
            idx = stack.pop()
            ans[idx] = v
        stack.append(i)
    return ans

def stack_simplify_path(path: str) -> str:
    """
    Simplify Unix path using stack.
    """
    parts = path.strip().split("/")
    stack: List[str] = []

    for p in parts:
        if p == "" or p == ".":
            continue
        if p == "..":
            if stack:
                stack.pop()
        else:
            stack.append(p)

    return "/" + "/".join(stack)


# =========================
# SORTED DICTIONARY demos
# =========================

def sort_by_key(pairs: List[Tuple[str, int]]) -> List[str]:
    """
    Sort key ASC.
    """
    d = dict(pairs)
    out = []
    for k in sorted(d):
        out.append(f"{k} {d[k]}")
    return out

def sort_by_value_then_key(pairs: List[Tuple[str, int]]) -> List[str]:
    """
    Sort by value ASC, tie-break by key ASC.
    """
    d = dict(pairs)
    items = sorted(d.items(), key=lambda kv: (kv[1], kv[0]))
    return [f"{k} {v}" for k, v in items]

def sort_topk_freq(arr: List[int], k: int) -> List[str]:
    """
    Top K frequent numbers.
    Sort by (freq DESC, value ASC).
    Output lines: "value freq"
    """
    c = Counter(arr)
    items = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))
    items = items[:k]
    return [f"{val} {freq}" for val, freq in items]


# =========================
# Demo runner
# =========================

def _run_all_demos() -> None:
    """
    Runs all examples with built-in sample inputs (learning mode).
    """
    print("=== HASH_FREQ ===")
    print("\n".join(hash_freq([4, 2, 4, 3, 2, 4, 9, 2])))

    print("\n=== HASH_TWO_SUM ===")
    print(hash_two_sum([2, 7, 11, 15, 1, 8], 9))

    print("\n=== HASH_GROUP_ANAGRAMS ===")
    print("\n".join(hash_group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])))

    print("\n=== STACK_VALID_PARENS ===")
    print(stack_valid_parens("({[]})"))
    print(stack_valid_parens("([)]"))

    print("\n=== STACK_NEXT_GREATER ===")
    print(" ".join(map(str, stack_next_greater([2, 1, 2, 4, 3]))))

    print("\n=== STACK_SIMPLIFY_PATH ===")
    print(stack_simplify_path("/a/./b/../../c/"))

    print("\n=== SORT_BY_KEY ===")
    pairs = [("bob", 10), ("alice", 12), ("dan", 7), ("carl", 7)]
    print("\n".join(sort_by_key(pairs)))

    print("\n=== SORT_BY_VALUE ===")
    print("\n".join(sort_by_value_then_key(pairs)))

    print("\n=== SORT_TOPK_FREQ ===")
    print("\n".join(sort_topk_freq([1, 1, 1, 2, 2, 3, 3, 3, 4, 5], 2)))


class Solution:
    @staticmethod
    def main() -> None:
        lines = _read_all_lines()
        if not lines:
            # Learning mode: no input -> run all demos
            _run_all_demos()
            return

        demo = lines[0].strip()

        # ---------------- HASH ----------------
        if demo == "HASH_FREQ":
            n = int(lines[1].strip())
            arr = list(map(int, lines[2].split()))[:n]
            _print_lines(hash_freq(arr))
            return

        if demo == "HASH_TWO_SUM":
            n = int(lines[1].strip())
            arr = list(map(int, lines[2].split()))[:n]
            target = int(lines[3].strip())
            sys.stdout.write(hash_two_sum(arr, target) + "\n")
            return

        if demo == "HASH_GROUP_ANAGRAMS":
            n = int(lines[1].strip())
            words = lines[2].split()[:n]
            _print_lines(hash_group_anagrams(words))
            return

        # ---------------- STACK ----------------
        if demo == "STACK_VALID_PARENS":
            s = lines[1].strip() if len(lines) > 1 else ""
            sys.stdout.write(stack_valid_parens(s) + "\n")
            return

        if demo == "STACK_NEXT_GREATER":
            n = int(lines[1].strip())
            arr = list(map(int, lines[2].split()))[:n]
            ans = stack_next_greater(arr)
            sys.stdout.write(" ".join(map(str, ans)) + "\n")
            return

        if demo == "STACK_SIMPLIFY_PATH":
            path = lines[1].strip() if len(lines) > 1 else "/"
            sys.stdout.write(stack_simplify_path(path) + "\n")
            return

        # ---------------- SORTED DICT ----------------
        if demo == "SORT_BY_KEY":
            m = int(lines[1].strip())
            pairs: List[Tuple[str, int]] = []
            for i in range(m):
                name, val = lines[2 + i].split()
                pairs.append((name, int(val)))
            _print_lines(sort_by_key(pairs))
            return

        if demo == "SORT_BY_VALUE":
            m = int(lines[1].strip())
            pairs = []
            for i in range(m):
                name, val = lines[2 + i].split()
                pairs.append((name, int(val)))
            _print_lines(sort_by_value_then_key(pairs))
            return

        if demo == "SORT_TOPK_FREQ":
            n = int(lines[1].strip())
            arr = list(map(int, lines[2].split()))[:n]
            k = int(lines[3].strip())
            _print_lines(sort_topk_freq(arr, k))
            return

        # Unknown demo
        sys.stdout.write(
            "Unknown DEMO_NAME. Run with no input to see available demos.\n"
        )


if __name__ == "__main__":
    Solution.main()
