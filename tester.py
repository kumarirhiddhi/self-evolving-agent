import re
import subprocess
import sys

SANDBOX = "(version 1)(allow default)(deny network*)(deny file-write*)"
FENCE = "`" * 3


def extract_code(reply):
    pattern = FENCE + r"(?:python)?\s*\n(.*?)" + FENCE
    match = re.search(pattern, reply, re.DOTALL)
    return match.group(1) if match else reply


def passes(code, test):
    command = ["sandbox-exec", "-p", SANDBOX, sys.executable, "-I", "-B",
               "-c", code + "\n\n" + test]
    try:
        result = subprocess.run(command, capture_output=True, timeout=10)
    except subprocess.TimeoutExpired:
        return False
    return result.returncode == 0


def score(reply, tests):
    code = extract_code(reply)
    passed = sum(passes(code, test) for test in tests)
    return passed / len(tests)
