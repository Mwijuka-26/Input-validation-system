
# CDF Language Interpreter - Ivy Ankunda (676924)

## Student Information
- **Full Name:** Ivy Ankunda
- **Registration Number:** 676924
- **File Name:** cdflang_676924.py
- **Implementation Language:** Python 3.11+
- **TAG:** ivda (iv from Ivy + da from Ankunda)

## Personalized Constants

Based on registration number 676924, extracting digits: a=6, b=7, c=6, d=9

| Constant | Formula | Calculation | Value |
|----------|---------|-------------|-------|
| K1 | 10 + a | 10 + 6 | 16 |
| K2 | 10 + b | 10 + 7 | 17 |
| K3 | 10 + c | 10 + 6 | 16 |
| K4 | 10 + d | 10 + 9 | 19 |
| THRESHOLD | a + c + 5 | 6 + 6 + 5 | 17 |
| WEIGHT | b + d + 3 | 7 + 9 + 3 | 19 |

## Language Design Overview

CDFLang is a custom mini-language with the following features:

### Data Types
- Numbers (integers)
- Strings
- Booleans (true/false)

### Language Features Implemented
1. **Variables** - Dynamic typing with `var` keyword
2. **Arithmetic Operations** - +, -, *, /
3. **Comparison Operations** - <, >, <=, >=, ==, !=
4. **Logical Operations** - and, or
5. **Control Structures**
   - If-else statements
   - While loops
6. **Abstraction** - Functions with parameters and return values
7. **Input/Output** - Print statements
8. **Error Handling** - Runtime error detection

### Scope Model
- **Lexical Scoping** (static scoping)
- Global scope and function-local scopes
- Variables declared in inner scopes don't leak to outer scopes

## How to Run the Interpreter

### Prerequisites
- Python 3.11 or higher installed

### Execution Command
```bash
python cdflang_676924.py