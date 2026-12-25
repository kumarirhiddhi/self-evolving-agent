HOLDOUT = [
    {"task": "Write caesar(s, k): shift letters by k places, wrapping around "
             "and keeping case. Leave other characters unchanged.",
     "tests": ["assert caesar('abc', 1) == 'bcd'",
               "assert caesar('xyz', 3) == 'abc'",
               "assert caesar('Hi, Z!', 1) == 'Ij, A!'",
               "assert caesar('b', -2) == 'z'"]},
    {"task": "Write spiral(m): return the elements of a matrix (list of rows) "
             "in clockwise spiral order.",
     "tests": ["assert spiral([[1,2],[3,4]]) == [1,2,4,3]",
               "assert spiral([[1,2,3],[4,5,6],[7,8,9]]) == [1,2,3,6,9,8,7,4,5]",
               "assert spiral([]) == []",
               "assert spiral([[1],[2],[3]]) == [1,2,3]"]},
    {"task": "Write add_binary(a, b): add two binary strings and return a "
             "binary string. Do not use int() or bin().",
     "tests": ["assert add_binary('11', '1') == '100'",
               "assert add_binary('0', '0') == '0'",
               "assert add_binary('1010', '1011') == '10101'"]},
    {"task": "Write longest_unique(s): return the length of the longest "
             "substring without repeated characters.",
     "tests": ["assert longest_unique('abcabcbb') == 3",
               "assert longest_unique('') == 0",
               "assert longest_unique('pwwkew') == 3",
               "assert longest_unique('abba') == 2"]},
]
