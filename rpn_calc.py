# Lab 5: The Postfix Calculator
#
# Finish the Stack class, evaluate_postfix and is_balanced below.
# The full instructions are in Lab_05_The_Postfix_Calculator.md (Part B).
#
# Run it with:  python rpn_calc.py
# Don't change main() or anything under the TESTS line at the bottom.

import base64
import hashlib
import sys

ASSIGNMENT_ID = "LAB05"


class Stack:
    # Only use push, pop, peek and is_empty from outside the class.

    def __init__(self):
        # TODO: create the list that will hold the items
        raise NotImplementedError

    def push(self, item):
        # TODO
        raise NotImplementedError

    def pop(self):
        # TODO: remove and return the top item
        # raise an IndexError if the stack is empty
        raise NotImplementedError

    def peek(self):
        # TODO: return the top item without removing it
        # raise an IndexError if the stack is empty
        raise NotImplementedError

    def is_empty(self):
        # TODO
        raise NotImplementedError


def evaluate_postfix(expression):
    # Evaluates a postfix (RPN) expression with spaces between the tokens.
    # Example: "6 2 3 + - 4 *"  ->  4.0
    # Operators: + - * /
    # Raise a ValueError if the expression is malformed: too many operators,
    # numbers left over at the end, division by zero...

    # TODO
    raise NotImplementedError


def is_balanced(expression):
    # Returns True if every (, [ and { is closed by the matching bracket,
    # in the right order.
    # Examples: "({[]})" -> True, "([)]" -> False, "(((" -> False
    # Use your Stack class. This one should return False, never crash.

    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------
# TESTS - don't change anything below this line
# ---------------------------------------------------------------


def get_student_id():
    # Your username goes into the token, so a copied token shows someone else's name
    student_id = input("Enter your USI username (e.g. cwill): ").strip()
    while not student_id:
        student_id = input("Username cannot be blank. Enter your USI username: ").strip()
    return student_id


def generate_token(assignment_id, student_id):
    digest = hashlib.sha256(f"CS311-{assignment_id}-{student_id}-VERIFIED".encode()).hexdigest()[:16]
    raw = f"CS311|{assignment_id}|{student_id}|PASS|{digest}"
    return base64.b64encode(raw.encode()).decode()


def print_success_banner(assignment_id):
    student_id = get_student_id()
    token = generate_token(assignment_id, student_id)
    print("\n" + "=" * 60)
    print(f"  ALL CHECKS PASSED -- {assignment_id}")
    print(f"  STUDENT: {student_id}")
    print("  SUCCESS TOKEN (paste this into Blackboard):")
    print(f"  {token}")
    print("=" * 60 + "\n")


def check(label, condition, failures):
    status = "PASS" if condition else "FAIL"
    print(f"  [{status}] {label}")
    if not condition:
        failures.append(label)


def main():
    failures = []

    print("Testing Stack...\n")
    s = Stack()
    check("new stack is empty", s.is_empty(), failures)
    s.push(1)
    s.push(2)
    check("peek returns top without removing", s.peek() == 2 and not s.is_empty(), failures)
    check("pop returns and removes top (LIFO order)", s.pop() == 2, failures)
    check("pop again returns first-pushed item", s.pop() == 1, failures)
    check("stack empty again after two pops", s.is_empty(), failures)
    try:
        s.pop()
        check("pop on empty stack raises", False, failures)
    except IndexError:
        check("pop on empty stack raises IndexError", True, failures)

    print("\nTesting evaluate_postfix...\n")
    postfix_cases = [
        ("6 2 3 + - 4 *", 4.0),    # Part A, Question 1: (6 - (2+3)) * 4 = 4
        ("2 3 +", 5.0),
        ("5 1 2 + 4 * + 3 -", 14.0),
        ("10 2 /", 5.0),
        ("4 2 -", 2.0),
        ("2 3 -", -1.0),           # order matters here!
        ("10 2 3 - /", -10.0),     # 2 3 - is -1, then 10 / -1
    ]

    for expr, expected in postfix_cases:
        try:
            result = evaluate_postfix(expr)
            check(f"evaluate_postfix('{expr}') == {expected}", abs(result - expected) < 1e-9, failures)
        except Exception as e:
            check(f"evaluate_postfix('{expr}') == {expected} (raised {e!r})", False, failures)

    malformed_cases = ["1 +", "1 2 3 +", "5 0 /"]
    for expr in malformed_cases:
        try:
            evaluate_postfix(expr)
            check(f"evaluate_postfix('{expr}') raises ValueError on malformed input", False, failures)
        except ValueError:
            check(f"evaluate_postfix('{expr}') raises ValueError on malformed input", True, failures)
        except Exception as e:
            check(f"evaluate_postfix('{expr}') raises ValueError, not {type(e).__name__}", False, failures)

    print("\nTesting is_balanced...\n")
    balanced_cases = [
        ("()", True), ("[]", True), ("{}", True),
        ("({[]})", True), ("(a[b]{c})", True), ("", True),
        ("(]", False), ("(((", False), (")))", False),
        ("([)]", False), ("{[()]}", True), ("{[(])}", False),
        ("(()", False), ("())", False),
    ]
    for expr, expected in balanced_cases:
        try:
            result = is_balanced(expr)
            check(f"is_balanced('{expr}') == {expected}", result == expected, failures)
        except Exception as e:
            check(f"is_balanced('{expr}') == {expected} (raised {e!r} instead of returning)", False, failures)

    print()
    if failures:
        print(f"{len(failures)} check(s) failed. No token issued.")
        return 1

    print_success_banner(ASSIGNMENT_ID)
    return 0


if __name__ == "__main__":
    sys.exit(main())
