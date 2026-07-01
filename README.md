# Git Practice Calculator

This is a very small Python project for practicing Git.

## Files

- `calculator.py`: contains simple `add(a, b)` and `subtract(a, b)` functions.
- `test_calculator.py`: contains tests that check whether the calculator functions work.

## Usage Example

You can import the functions and call them from Python:

```python
from calculator import add, subtract

print(add(2, 3))       # 5
print(subtract(7, 4))  # 3
```

## How to Run the Tests

If `pytest` is installed, run:

```bash
python -m pytest
```

Expected result:

```text
2 passed
```
