# Week 1: Python Fundamentals

This week you write small programs that use variables, data types, strings, f-strings, input, and type conversions.

## Your tasks — all in `exercises.py`

Open `exercises.py` and complete each function. Every function has a docstring that explains the task and shows an example.

### 1. Temperature converter
- `c_to_f(celsius)` — convert Celsius to Fahrenheit.
- `f_to_c(fahrenheit)` — convert Fahrenheit to Celsius.

### 2. Receipt calculator
- `receipt_total(subtotal, tax_rate, tip_rate)` — return the final amount: the subtotal plus tax and tip (both calculated on the subtotal), **rounded to 2 decimals**. Tax and tip rates are decimals, so 8% tax is `0.08`.

### 3. String drills
- `initials(full_name)` — return the initials with dots, e.g. `"Rene Kouakou"` → `"R.K."`
- `reverse_word(word)` — return the word spelled backwards.
- `count_vowels(text)` — count the vowels (a, e, i, o, u), upper or lower case.

## Run the self-check tests

From this folder, in your VS Code terminal:

```
python -m pytest
```

A test failure tells you which function to look at — read the failure message, fix the function, and run the tests again. That loop is the normal way programmers work!

## Stretch goal (optional)

Add a small `if __name__ == "__main__":` block at the bottom of `exercises.py` that asks the user for a temperature with `input()`, converts it, and prints the result with an f-string formatted to 1 decimal place.

## Submitting

When all the tests pass, **push your work to your own copy of this repository** (the one you created with "Use this template"), then paste your repo link as your submission in Google Classroom.
