# Lab 5: The Postfix Calculator

**Due:** Monday, September 21, 2026 at 11:59 PM

This week we put the stack to work on two classic problems: evaluating postfix
expressions (the way old HP calculators did it) and checking whether brackets
are balanced.

## What to do

1. Click **Use this template**, create your copy and clone it.
2. Finish `Stack`, `evaluate_postfix` and `is_balanced` in `rpn_calc.py`.
3. Run it:

   ```
   python rpn_calc.py
   ```

4. When every check passes, it prints a Success Token. Submit the completed
   file, your Part A work and the token on Blackboard.

## Tips

- Order matters when you pop two numbers. `2 3 -` is -1, not 1.
- An empty string counts as balanced.
- Test as you go: get `Stack` passing before you start on the other two.
