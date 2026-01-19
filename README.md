# thoughtful-ai

A Python package sorting system that categorizes packages based on their dimensions and mass.

## Overview

This program determines how packages should be handled based on their size (bulkiness) and weight. Packages are classified into three categories: `STANDARD`, `SPECIAL`, or `REJECTED`.

## Features

- **Bulkiness Detection**: Checks if a package is bulky based on:
  - Any single dimension (width, height, or length) ≥ 150 cm, OR
  - Volume ≥ 1,000,000 cm³
  
- **Weight Detection**: Checks if a package is heavy (mass ≥ 20 kg)

- **Classification System**:
  - `STANDARD`: Package is neither bulky nor heavy
  - `SPECIAL`: Package is either bulky or heavy (but not both)
  - `REJECTED`: Package is both bulky and heavy

## Usage

Run the program:

```bash
python main.py
```

Enter the package dimensions and mass when prompted:
- Width (cm) - must be positive
- Height (cm) - must be positive
- Length (cm) - must be positive
- Mass (kg) - must be positive

The program will display the classification and continue accepting new packages. Invalid inputs (non-positive values) will be rejected with an error message. To exit, press CMD + C (Mac) or Ctrl + C (Windows).

## Example

```
Enter the width (cms): 100
Enter the height (cms): 100
Enter the length (cms): 100
Enter the mass (kgs): 15

The stack is STANDARD
--------------------------------

Enter the width (cms): 160
Enter the height (cms): 50
Enter the length (cms): 50
Enter the mass (kgs): 10

The stack is SPECIAL
--------------------------------

Enter the width (cms): 160
Enter the height (cms): 50
Enter the length (cms): 50
Enter the mass (kgs): 25

The stack is REJECTED
--------------------------------
```

## Requirements

- Python 3.x

## Function Reference

### `sort(width, height, length, mass)`

Categorizes a package based on its dimensions and mass.

**Parameters:**
- `width` (int): Package width in centimeters
- `height` (int): Package height in centimeters
- `length` (int): Package length in centimeters
- `mass` (int): Package mass in kilograms

**Returns:**
- `str`: One of `"STANDARD"`, `"SPECIAL"`, or `"REJECTED"`