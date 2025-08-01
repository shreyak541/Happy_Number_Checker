# Happy Number Checker

This Python script checks whether a given number is a **Happy Number**.

---

## What Is a Happy Number?

A number is called **Happy** if:
1. You repeatedly replace the number by the sum of the squares of its digits.
2. Eventually, you reach **1**.

If this process results in an endless cycle (never reaching 1), the number is **not happy**.

---

## Example

- **19 is a Happy Number**  
  1² + 9² = 82  
  8² + 2² = 68  
  6² + 8² = 100  
  1² + 0² + 0² = 1 ✓

- **4 is NOT a Happy Number**  
  Reaches a cycle that never includes 1.

---

## How to Run

Save the file as `happy_number_checker.py` and run:

```bash
python happy_number_checker.py
