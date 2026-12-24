HOLDOUT = [
    {"task": "Write is_balanced(s): return True if the brackets ()[]{} in s "
             "are balanced. Ignore other characters.",
     "tests": ["assert is_balanced('{[()]}')",
               "assert not is_balanced('([)]')",
               "assert not is_balanced('((')",
               "assert is_balanced('a(b)c')"]},
    {"task": "Write rle(s): run-length encode a string, so 'aaab' "
             "becomes 'a3b1'.",
     "tests": ["assert rle('aaabccd') == 'a3b1c2d1'",
               "assert rle('') == ''",
               "assert rle('z' * 10) == 'z10'"]},
    {"task": "Write merge_intervals(x): merge overlapping or touching "
             "[start, end] lists and return them sorted.",
     "tests": ["assert merge_intervals([[1,3],[2,6],[8,10]]) == [[1,6],[8,10]]",
               "assert merge_intervals([]) == []",
               "assert merge_intervals([[5,7],[1,2]]) == [[1,2],[5,7]]",
               "assert merge_intervals([[1,4],[4,5]]) == [[1,5]]"]},
    {"task": "Write to_base(n, b): return integer n as a lowercase string in "
             "base b (2 to 36), with '-' for negatives.",
     "tests": ["assert to_base(255, 16) == 'ff'",
               "assert to_base(0, 2) == '0'",
               "assert to_base(-5, 2) == '-101'",
               "assert to_base(35, 36) == 'z'"]},
]
