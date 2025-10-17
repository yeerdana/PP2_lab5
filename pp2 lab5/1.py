import re

def has_a_then_b(s: str) -> bool:
    return bool(re.search(r'ab*', s))

# demo
tests = ["a", "ab", "abbbb", "ac", "ba"]
print([has_a_then_b(t) for t in tests])