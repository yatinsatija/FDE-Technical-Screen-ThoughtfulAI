# Package Sorting System

A simple Python program that sorts packages for a robotic automation factory. This was my solution to a coding challenge for sorting packages based on their size and weight.

## What it does

The program takes package dimensions (width, height, length) and mass as input, then decides which stack the package should go to:

- **STANDARD** - Normal packages that can be handled automatically
- **SPECIAL** - Packages that need special handling (either too big or too heavy)  
- **REJECTED** - Packages that can't be processed (both too big AND too heavy)

## How the sorting works

A package is considered:
- **Bulky** if its volume is 1,000,000 cm³ or more, OR any dimension is 150 cm or more
- **Heavy** if its mass is 20 kg or more

## Usage

Just run the file to see all the tests:
```bash
python package_sorting_logic.py
```

Or use it in your own code:
```python
from package_sorting_logic import sort

# Example: 50cm x 50cm x 50cm package weighing 25kg
result = sort(50, 50, 50, 25)
print(result)  # Output: "SPECIAL" (heavy but not bulky)
```

## Examples

```python
# Small package - goes to standard
sort(10, 10, 10, 5)     # Returns "STANDARD"

# Big volume - needs special handling  
sort(100, 100, 100, 10)  # Returns "SPECIAL" 

# Heavy package - needs special handling
sort(50, 50, 50, 25)     # Returns "SPECIAL"

# Long package - needs special handling
sort(200, 10, 10, 5)     # Returns "SPECIAL"

# Both big and heavy - gets rejected
sort(200, 200, 200, 50)  # Returns "REJECTED"
```

## Testing

The program includes lots of test cases to make sure everything works correctly:

- **Basic tests** - normal packages, big packages, heavy packages
- **Edge case tests** - packages right at the limits, zero dimensions, negative values
- **Boundary tests** - packages exactly at 150cm, 20kg, or 1,000,000 cm³

When you run the file, it will test all these cases automatically and show you the results.

## Requirements

- Python 3.x (tested with Python 3.10)
- No external libraries needed

## Files

- `package_sorting_logic.py` - Main program with the sorting function and all tests
