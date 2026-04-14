
---

## Tool_Use_Log.md (Updated for Ivy Ankunda - 676924)

```markdown
# Tool Use Log - Ivy Ankunda (676924)
# Course: APT1030A
# Exam: End Semester Practical Exam

## Development Tools

| Date | Tool | Version | Purpose |
|------|------|---------|---------|
| 2026-04-14 | Python | 3.11.5 | Primary implementation language for interpreter |
| 2026-04-14 | VS Code | 1.85.0 | Code editor and IDE |
| 2026-04-14 | Windows Terminal | 1.18.0 | Command-line execution environment |
| 2026-04-14 | Git | 2.42.0 | Version control for code management |

## Python Libraries Used

| Library | Version | Purpose |
|---------|---------|---------|
| re | Built-in | Regular expressions (reserved for future extensions) |
| sys | Built-in | System-specific parameters |
| dataclasses | Built-in | AST node definitions |
| typing | Built-in | Type hints for better code clarity |
| hashlib | Built-in | Generate fingerprint for integrity signature |

*Note: Only Python standard libraries were used. No external dependencies required.*

## Development Process

### Phase 1: Design (30 minutes)
- **Tool:** Pen and paper, Notepad
- **Activity:** Designed language syntax, scope model, and architecture
- **Output:** Language specification document

### Phase 2: Lexer Implementation (45 minutes)
- **Tool:** VS Code with Python extension
- **Activity:** Implemented tokenizer with support for keywords, identifiers, numbers, strings, operators
- **Challenges:** Handling multi-character operators (==, !=, <=, >=)
- **Solution:** Lookahead mechanism in `_read_operator()` method

### Phase 3: Parser Implementation (60 minutes)
- **Tool:** VS Code, Python debugger
- **Activity:** Implemented recursive descent parser with precedence climbing
- **Challenges:** Expression precedence and function call parsing
- **Solution:** Implemented precedence levels (multiplication → addition → comparison → equality → logical)

### Phase 4: Symbol Table Implementation (30 minutes)
- **Tool:** VS Code
- **Activity:** Implemented scope-aware symbol table with lexical scoping
- **Challenges:** Maintaining scope hierarchy
- **Solution:** Stack-based scope management

### Phase 5: Interpreter Implementation (60 minutes)
- **Tool:** VS Code, Python debugger
- **Activity:** Implemented AST walker with execution logic
- **Challenges:** Function call frame management and return values
- **Solution:** Separate evaluation and execution methods with return value tracking

### Phase 6: Testing & Debugging (45 minutes)
- **Tool:** Python interactive shell, VS Code debugger
- **Activity:** Created 3 negative tests and verified sample program
- **Challenges:** Edge cases in error handling
- **Solution:** Comprehensive try-catch blocks and meaningful error messages

### Phase 7: Documentation (30 minutes)
- **Tool:** VS Code, Markdown Preview
- **Activity:** Wrote README.md and Tool_Use_Log.md
- **Output:** Complete documentation package

## Testing Environment

| Component | Configuration |
|-----------|---------------|
| OS | Windows 11 Pro / Ubuntu 22.04 (tested on both) |
| CPU | Intel Core i7 / AMD Ryzen 5 |
| RAM | 16GB |
| Python | 3.11.5 |
| Terminal | PowerShell 7.3 / Bash 5.1 |

## Test Execution Log

### Test Run 1: Sample Program
