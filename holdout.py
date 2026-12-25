HOLDOUT = [
    {"task": "Write is_match(s, p): return True if pattern p matches the whole "
             "string s. '.' matches any one character and '*' means zero or "
             "more of the previous element. Do not import re.",
     "tests": ["assert not is_match('aa', 'a')",
               "assert is_match('ab', '.*')",
               "assert is_match('aab', 'c*a*b')",
               "assert not is_match('mississippi', 'mis*is*p*.')"]},
    {"task": "Write count_breaks(s, words): return the number of ways to split "
             "s into words from the list. Words can be reused. It must be "
             "fast for long strings.",
     "tests": ["assert count_breaks('catsanddog', "
               "['cat','cats','and','sand','dog']) == 2",
               "assert count_breaks('abc', ['ab']) == 0",
               "assert count_breaks('a' * 30, ['a','aa']) == 1346269",
               "assert count_breaks('a' * 80, ['a','aa']) > 10**16"]},
    {"task": "Write min_window(s, t): return the shortest substring of s that "
             "contains every character of t, including duplicates, or ''.",
     "tests": ["assert min_window('ADOBECODEBANC', 'ABC') == 'BANC'",
               "assert min_window('a', 'aa') == ''",
               "assert min_window('aa', 'aa') == 'aa'",
               "assert min_window('bba', 'ab') == 'ba'"]},
    {"task": "Write decode(s): expand strings such as '3[a]2[bc]' into "
             "'aaabcbc'. Brackets can be nested and counts can have "
             "several digits.",
     "tests": ["assert decode('3[a]2[bc]') == 'aaabcbc'",
               "assert decode('3[a2[c]]') == 'accaccacc'",
               "assert decode('10[a]') == 'a' * 10",
               "assert decode('2[abc]3[cd]ef') == 'abcabccdcdcdef'"]},
]
