TASKS = [
    {
        "task": "Write evaluate(s): evaluate an integer expression string with "
                "+ - * /, parentheses and unary minus. Division truncates "
                "toward zero. Do not use eval.",
        "visible": ["assert evaluate('2+3*4') == 14",
                    "assert evaluate('10-4-3') == 3",
                    "assert evaluate('-7/2') == -3"],
        "hidden": ["assert evaluate('(2+3)*4') == 20",
                   "assert evaluate('2*-(3+1)') == -8"],
    },
    {
        "task": "Write next_palindrome(n): return the smallest palindrome "
                "strictly greater than the non-negative integer n.",
        "visible": ["assert next_palindrome(9) == 11",
                    "assert next_palindrome(123) == 131",
                    "assert next_palindrome(99) == 101"],
        "hidden": ["assert next_palindrome(1991) == 2002",
                   "assert next_palindrome(0) == 1"],
    },
    {
        "task": "Write summarize(nums): turn a list of integers into a range "
                "string such as '1-3,5'. Sort and remove duplicates first.",
        "visible": ["assert summarize([1,2,3,5,7,8]) == '1-3,5,7-8'",
                    "assert summarize([]) == ''",
                    "assert summarize([3,1,2,2]) == '1-3'"],
        "hidden": ["assert summarize([4]) == '4'",
                   "assert summarize([-3,-2,-1]) == '-3--1'"],
    },
]
