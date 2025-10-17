import re

def a_then_two_or_three_b(s: str) -> bool:
    return bool(re.search(r'ab{2,3}', s))

print(a_then_two_or_three_b("abb"), a_then_two_or_three_b("abbb"), a_then_two_or_three_b("ab"))