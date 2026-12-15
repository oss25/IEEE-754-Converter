# IEEE 754 Single-Precision Converter (`iee.py`)

A Python implementation that converts decimal numbers into **32-bit IEEE 754 floating-point binary representation**, structured around the floating-point conversion methodology taught in **Morris Mano's *Digital Design*** and the IEEE 754 single-precision standard.

## Overview

This project implements the `ieee(number)` function in `iee.py`, breaking down decimal numbers into the three standard IEEE 754 fields:

- **Sign bit (`s` — 1 bit):** `1` for negative numbers and `0` for non-negative numbers.
- **Biased exponent (`e` — 8 bits):** Computed as `E + bias`, where `bias = 127` for single-precision floating-point numbers, formatted as an 8-bit binary string.
- **Mantissa / significand (`m` — 23 bits):** Extracted after normalizing the binary number (omitting the leading `1` bit) and padded or truncated to 23 bits.

## Methodology (Morris Mano's *Digital Design* Approach)

Following the conversion flow presented in Morris Mano's *Digital Design*:

1. **Sign & Zero Handling:** Determines the sign bit (`s`) from the input number and immediately returns the all-zero 32-bit representation when the number is `0`.
2. **Decimal-to-Binary Conversion:** Separates the magnitude into an integer part (`int_part`) and a fractional part (`frac_part`), converting the integer part to binary and repeatedly multiplying the fractional part by `2` to extract fractional bits.
3. **Normalization:** Shifts the binary point to normalize the number and determines the exponent `E` (handling both numbers with a non-zero integer part and pure fractions starting with `1` after the radix point).
4. **Biasing & Bit Packing:** Adds the bias (`127`) to `E` to form the 8-bit exponent field `e`, assembles the 23-bit mantissa `m`, and concatenates `s + e + m` into a 32-bit binary string.

## Bit Layout (32-bit Single Precision)

| Field | Bits | Width | Notes |
| :--- | :---: | :---: | :--- |
| **Sign (`s`)** | Bit 31 | 1 bit | `0` = positive/zero, `1` = negative |
| **Exponent (`e`)** | Bits 30–23 | 8 bits | Biased exponent (`E + 127`) |
| **Mantissa (`m`)** | Bits 22–0 | 23 bits | Normalized fractional bits (padded with `0`s to 23 bits) |

## Usage

```python
from iee import ieee

print(ieee(0))
print(ieee(-23.1))
print(ieee(5.75))
print(ieee(3.1))
print(ieee(-0.2))
