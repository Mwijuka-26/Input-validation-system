# filename: cdflang_676924.py
import re
import sys
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

# ========== PERSONALIZED CONSTANTS (Based on registration 676924) ==========
# Using digits: 6,7,6,9 from registration number 676924
a, b, c, d = 6, 7, 6, 9
K1 = 10 + a  # 16
K2 = 10 + b  # 17
K3 = 10 + c  # 16
K4 = 10 + d  # 19
THRESHOLD = a + c + 5  # 6+6+5 = 17
WEIGHT = b + d + 3     # 7+9+3 = 19

# TAG = first two letters of first name (Ivy -> iv) + last two letters of surname (Ankunda -> da)
TAG = "iv" + "da"  # "ivda"

# Registration number
REG_NUMBER = "676924"

# ========== TOKENIZER ==========
class TokenType:
    KEYWORD = "KEYWORD"
    IDENTIFIER = "IDENTIFIER"
    NUMBER = "NUMBER"
    STRING = "STRING"
    OPERATOR = "OPERATOR"
    PUNCTUATION = "PUNCTUATION"
    EOF = "EOF"

class Token:
    def __init__(self, type_, value, line=1, col=1):
        self.type = type_
        self.value = value
        self.line = line
        self.col = col
    
    def __repr__(self):
        return f"Token({self.type}, '{self.value}')"

class Lexer:
    keywords = {'var', 'if', 'else', 'while', 'func', 'return', 'print', 'error', 'true', 'false'}
    operators = {'=', '+', '-', '*', '/', '<', '>', '==', '!=', '<=', '>='}
    
    def __init__(self, source):
        self.source = source
        self.pos = 0
        self.line = 1
        self.col = 1
        self.tokens = []
    
    def tokenize(self):
        while self.pos < len(self.source):
            ch = self.source[self.pos]
            
            if ch in ' \t\r':
                self._advance()
                continue
            elif ch == '\n':
                self.line += 1
                self.col = 1
                self.pos += 1
                continue
            elif ch.isdigit():
                self._read_number()
            elif ch.isalpha() or ch == '_':
                self._read_identifier()
            elif ch in self.operators:
                self._read_operator()
            elif ch in '();{}':
                self.tokens.append(Token(TokenType.PUNCTUATION, ch, self.line, self.col))
                self._advance()
            elif ch == '"':
                self._read_string()
            elif ch == '/':
                if self.pos + 1 < len(self.source) and self.source[self.pos + 1] == '/':
                    while self.pos < len(self.source) and self.source[self.pos] != '\n':
                        self._advance()
                else:
                    self.tokens.append(Token(TokenType.OPERATOR, '/', self.line, self.col))
                    self._advance()
            else:
                self.tokens.append(Token(TokenType.ERROR, f"Unknown char: {ch}", self.line, self.col))
                self._advance()
        
        self.tokens.append(Token(TokenType.EOF, "", self.line, self.col))
        return self.tokens
    
    def _advance(self):
        self.pos += 1
        self.col += 1
    
    def _read_number(self):
        num = ""
        while self.pos < len(self.source) and self.source[self.pos].isdigit():
            num += self.source[self.pos]
            self._advance()
        self.tokens.append(Token(TokenType.NUMBER, int(num), self.line, self.col - len(num)))
    
    def _read_identifier(self):
        ident = ""
        while self.pos < len(self.source) and (self.source[self.pos].isalnum() or self.source[self.pos] == '_'):
            ident += self.source[self.pos]
            self._advance()
        tok_type = TokenType.KEYWORD if ident in self.keywords else TokenType.IDENTIFIER
        self.tokens.append(Token(tok_type, ident, self.line, self.col - len(ident)))
    
    def _read_operator(self):
        op = self.source[self.pos]
        self._advance()
        if self.pos < len(self.source) and self.source[self.pos] in '=' and op in '=!<>':
            op += self.source[self.pos]
            self._advance()
        self.tokens.append(Token(TokenType.OPERATOR, op, self.line, self.col - len(op)))
    
    def _read_string(self):
        self._advance()
        string_val = ""
        while self.pos < len(self.source) and self.source[self.pos] != '"':
            string_val += self.source[self.pos]
            self._advance()
        self._advance()
        self.tokens.append(Token(TokenType.STRING, string_val, self.line, self.col - len(string_val) - 2))

# ========== PARSER & AST ==========
class ASTNode:
    pass

class Program(ASTNode):
    def __init__(self, statements):
        self.statements = statements

class VarDecl(ASTNode):
    def __init__(self, name, value):
        self.name = name
        self.value = value

class Assign(ASTNode):
    def __init__(self, name, value):
        self.name = name
        self.value = value

class IfStatement(ASTNode):
    def __init__(self, condition, then_body, else_body=None):
        self.condition = condition
        self.then_body = then_body
        self.else_body = else_body

class WhileLoop(ASTNode):
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

class FuncDef(ASTNode):
    def __init__(self, name, params, body):
        self.name = name
        self.params = params
        self.body = body

class ReturnStmt(ASTNode):
    def __init__(self, value):
        self.value = value

class PrintStmt(ASTNode):
    def __init__(self, expr):
        self.expr = expr

class BinaryOp(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class Number(ASTNode):
    def __init__(self, value):
        self.value = value

class Variable(ASTNode):
    def __init__(self, name):
        self.name = name

class String(ASTNode):
    def __init__(self, value):
        self.value = value

class FuncCall(ASTNode):
    def __init__(self, name, args):
        self.name = name
        self.args = args

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
    
    def parse(self):
        statements = []
        while self._current().type != TokenType.EOF:
            stmt = self._statement()
            if stmt:
                statements.append(stmt)
        return Program(statements)
    
    def _current(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else Token(TokenType.EOF, "")
    
    def _match(self, type_, value=None):
        tok = self._current()
        if tok.type == type_:
            if value is None or tok.value == value:
                self.pos += 1
                return tok
        return None
    
    def _expect(self, type_, value=None):
        tok = self._match(type_, value)
        if not tok:
            raise Exception(f"Expected {type_} {value if value else ''} at line {self._current().line}")
        return tok
    
    def _statement(self):
        tok = self._current()
        
        if tok.type == TokenType.KEYWORD:
            if tok.value == 'var':
                return self._var_decl()
            elif tok.value == 'if':
                return self._if_stmt()
            elif tok.value == 'while':
                return self._while_stmt()
            elif tok.value == 'func':
                return self._func_def()
            elif tok.value == 'print':
                return self._print_stmt()
            elif tok.value == 'return':
                return self._return_stmt()
        
        if tok.type == TokenType.IDENTIFIER:
            name = tok.value
            self.pos += 1
            if self._current().type == TokenType.PUNCTUATION and self._current().value == '(':
                return self._func_call_stmt(name)
            else:
                self._expect(TokenType.OPERATOR, '=')
                expr = self._expression()
                return Assign(name, expr)
        
        return None
    
    def _func_call_stmt(self, name):
        self._expect(TokenType.PUNCTUATION, '(')
        args = []
        if self._current().value != ')':
            args.append(self._expression())
            while self._match(TokenType.PUNCTUATION, ','):
                args.append(self._expression())
        self._expect(TokenType.PUNCTUATION, ')')
        return FuncCall(name, args)
    
    def _var_decl(self):
        self._expect(TokenType.KEYWORD, 'var')
        name = self._expect(TokenType.IDENTIFIER).value
        self._expect(TokenType.OPERATOR, '=')
        expr = self._expression()
        return VarDecl(name, expr)
    
    def _if_stmt(self):
        self._expect(TokenType.KEYWORD, 'if')
        condition = self._expression()
        then_body = self._block()
        else_body = None
        if self._match(TokenType.KEYWORD, 'else'):
            else_body = self._block()
        return IfStatement(condition, then_body, else_body)
    
    def _while_stmt(self):
        self._expect(TokenType.KEYWORD, 'while')
        condition = self._expression()
        body = self._block()
        return WhileLoop(condition, body)
    
    def _func_def(self):
        self._expect(TokenType.KEYWORD, 'func')
        name = self._expect(TokenType.IDENTIFIER).value
        self._expect(TokenType.PUNCTUATION, '(')
        params = []
        if self._current().value != ')':
            params.append(self._expect(TokenType.IDENTIFIER).value)
            while self._match(TokenType.PUNCTUATION, ','):
                params.append(self._expect(TokenType.IDENTIFIER).value)
        self._expect(TokenType.PUNCTUATION, ')')
        body = self._block()
        return FuncDef(name, params, body)
    
    def _print_stmt(self):
        self._expect(TokenType.KEYWORD, 'print')
        expr = self._expression()
        return PrintStmt(expr)
    
    def _return_stmt(self):
        self._expect(TokenType.KEYWORD, 'return')
        expr = self._expression()
        return ReturnStmt(expr)
    
    def _block(self):
        self._expect(TokenType.PUNCTUATION, '{')
        statements = []
        while self._current().type != TokenType.PUNCTUATION or self._current().value != '}':
            if self._current().type == TokenType.EOF:
                raise Exception("Unclosed block")
            stmt = self._statement()
            if stmt:
                statements.append(stmt)
        self._expect(TokenType.PUNCTUATION, '}')
        return statements
    
    def _expression(self):
        return self._logical_or()
    
    def _logical_or(self):
        left = self._logical_and()
        while self._match(TokenType.OPERATOR, 'or'):
            right = self._logical_and()
            left = BinaryOp(left, 'or', right)
        return left
    
    def _logical_and(self):
        left = self._equality()
        while self._match(TokenType.OPERATOR, 'and'):
            right = self._equality()
            left = BinaryOp(left, 'and', right)
        return left
    
    def _equality(self):
        left = self._comparison()
        while True:
            op = self._current()
            if op.type == TokenType.OPERATOR and op.value in ('==', '!='):
                self.pos += 1
                right = self._comparison()
                left = BinaryOp(left, op.value, right)
            else:
                break
        return left
    
    def _comparison(self):
        left = self._addition()
        while True:
            op = self._current()
            if op.type == TokenType.OPERATOR and op.value in ('<', '>', '<=', '>='):
                self.pos += 1
                right = self._addition()
                left = BinaryOp(left, op.value, right)
            else:
                break
        return left
    
    def _addition(self):
        left = self._multiplication()
        while True:
            op = self._current()
            if op.type == TokenType.OPERATOR and op.value in ('+', '-'):
                self.pos += 1
                right = self._multiplication()
                left = BinaryOp(left, op.value, right)
            else:
                break
        return left
    
    def _multiplication(self):
        left = self._primary()
        while True:
            op = self._current()
            if op.type == TokenType.OPERATOR and op.value in ('*', '/'):
                self.pos += 1
                right = self._primary()
                left = BinaryOp(left, op.value, right)
            else:
                break
        return left
    
    def _primary(self):
        tok = self._current()
        
        if tok.type == TokenType.NUMBER:
            self.pos += 1
            return Number(tok.value)
        
        if tok.type == TokenType.STRING:
            self.pos += 1
            return String(tok.value)
        
        if tok.type == TokenType.IDENTIFIER:
            self.pos += 1
            if self._current().type == TokenType.PUNCTUATION and self._current().value == '(':
                self.pos += 1
                args = []
                if self._current().value != ')':
                    args.append(self._expression())
                    while self._match(TokenType.PUNCTUATION, ','):
                        args.append(self._expression())
                self._expect(TokenType.PUNCTUATION, ')')
                return FuncCall(tok.value, args)
            return Variable(tok.value)
        
        if tok.type == TokenType.PUNCTUATION and tok.value == '(':
            self.pos += 1
            expr = self._expression()
            self._expect(TokenType.PUNCTUATION, ')')
            return expr
        
        raise Exception(f"Unexpected token: {tok}")

# ========== SYMBOL TABLE ==========
class Symbol:
    def __init__(self, name, type_, scope, value=None):
        self.name = name
        self.type = type_
        self.scope = scope
        self.value = value
    
    def __repr__(self):
        return f"Symbol({self.name}, {self.type}, {self.scope}, {self.value})"

class SymbolTable:
    def __init__(self):
        self.symbols = []
        self.scope_stack = ["global"]
        self.scope_counter = 0
    
    def enter_scope(self, scope_name=None):
        if scope_name is None:
            self.scope_counter += 1
            scope_name = f"scope_{self.scope_counter}"
        self.scope_stack.append(scope_name)
    
    def exit_scope(self):
        if len(self.scope_stack) > 1:
            return self.scope_stack.pop()
        return None
    
    def current_scope(self):
        return self.scope_stack[-1]
    
    def declare(self, name, type_, value=None):
        scope = self.current_scope()
        for sym in self.symbols:
            if sym.name == name and sym.scope == scope:
                raise Exception(f"Redeclaration error: '{name}' already declared in scope '{scope}'")
        
        self.symbols.append(Symbol(name, type_, scope, value))
    
    def lookup(self, name):
        for scope in reversed(self.scope_stack):
            for sym in self.symbols:
                if sym.name == name and sym.scope == scope:
                    return sym
        return None
    
    def update(self, name, value):
        sym = self.lookup(name)
        if sym is None:
            raise Exception(f"Undefined variable: '{name}'")
        sym.value = value
    
    def get_all_symbols(self):
        return self.symbols
    
    def display(self):
        print("\n" + "="*70)
        print("SYMBOL TABLE - Ivy Ankunda (676924)")
        print("="*70)
        print(f"{'Name':<15} {'Type':<10} {'Scope':<20} {'Value':<20}")
        print("-"*70)
        for sym in self.symbols:
            print(f"{sym.name:<15} {sym.type:<10} {sym.scope:<20} {str(sym.value):<20}")
        print("="*70)

# ========== INTERPRETER ==========
class Interpreter:
    def __init__(self):
        self.symbol_table = SymbolTable()
        self.functions = {}
        self.return_value = None
        self.output_lines = []
    
    def evaluate(self, node):
        if isinstance(node, Number):
            return node.value
        elif isinstance(node, String):
            return node.value
        elif isinstance(node, Variable):
            sym = self.symbol_table.lookup(node.name)
            if not sym:
                raise Exception(f"Undefined variable: '{node.name}'")
            return sym.value
        elif isinstance(node, BinaryOp):
            left = self.evaluate(node.left)
            right = self.evaluate(node.right)
            
            if node.op == '+': return left + right
            if node.op == '-': return left - right
            if node.op == '*': return left * right
            if node.op == '/': 
                if right == 0:
                    raise Exception(f"Division by zero")
                return left / right
            if node.op == '<': return left < right
            if node.op == '>': return left > right
            if node.op == '<=': return left <= right
            if node.op == '>=': return left >= right
            if node.op == '==': return left == right
            if node.op == '!=': return left != right
            if node.op == 'and': return left and right
            if node.op == 'or': return left or right
        
        elif isinstance(node, FuncCall):
            if node.name not in self.functions:
                raise Exception(f"Undefined function: '{node.name}'")
            
            func = self.functions[node.name]
            if len(node.args) != len(func['params']):
                raise Exception(f"Function '{node.name}' expects {len(func['params'])} arguments, got {len(node.args)}")
            
            args_values = [self.evaluate(arg) for arg in node.args]
            
            self.symbol_table.enter_scope(f"func_{node.name}")
            
            for param, value in zip(func['params'], args_values):
                self.symbol_table.declare(param, "any", value)
            
            self.return_value = None
            for stmt in func['body']:
                self.execute(stmt)
                if self.return_value is not None:
                    break
            
            result = self.return_value
            self.symbol_table.exit_scope()
            return result
        
        return None
    
    def execute(self, node):
        if isinstance(node, Program):
            for stmt in node.statements:
                self.execute(stmt)
        
        elif isinstance(node, VarDecl):
            value = self.evaluate(node.value)
            self.symbol_table.declare(node.name, "any", value)
        
        elif isinstance(node, Assign):
            value = self.evaluate(node.value)
            self.symbol_table.update(node.name, value)
        
        elif isinstance(node, IfStatement):
            condition = self.evaluate(node.condition)
            if condition:
                self.symbol_table.enter_scope("if_branch")
                for stmt in node.then_body:
                    self.execute(stmt)
                self.symbol_table.exit_scope()
            elif node.else_body:
                self.symbol_table.enter_scope("else_branch")
                for stmt in node.else_body:
                    self.execute(stmt)
                self.symbol_table.exit_scope()
        
        elif isinstance(node, WhileLoop):
            self.symbol_table.enter_scope("loop")
            while self.evaluate(node.condition):
                for stmt in node.body:
                    self.execute(stmt)
            self.symbol_table.exit_scope()
        
        elif isinstance(node, FuncDef):
            self.functions[node.name] = {
                'params': node.params,
                'body': node.body
            }
        
        elif isinstance(node, PrintStmt):
            value = self.evaluate(node.expr)
            output = f"PRINT: {value}"
            self.output_lines.append(output)
            print(output)
        
        elif isinstance(node, ReturnStmt):
            self.return_value = self.evaluate(node.value)
    
    def run(self, ast):
        try:
            self.execute(ast)
            return True
        except Exception as e:
            error_msg = f"RUNTIME ERROR: {e}"
            self.output_lines.append(error_msg)
            print(error_msg)
            return False

# ========== SAMPLE PROGRAM for Ivy Ankunda (676924) ==========
def create_sample_program():
    return f"""
// ============================================================
// CDF Language Sample Program
// Student: Ivy Ankunda (676924)
// Domain: Student Grade Management System
// Personalized Constants: K1={K1}, K2={K2}, K3={K3}, K4={K4}
// THRESHOLD={THRESHOLD}, WEIGHT={WEIGHT}, TAG={TAG}
// ============================================================

// Variable declarations (at least 3 variables)
var student_score = 0
var total_grade = 0
var is_passing = false
var course_code = "CS101"

// Function definition (abstraction construct)
func calculate_grade(score, threshold) {{
    var adjusted_score = score + {WEIGHT}
    if adjusted_score >= threshold {{
        return "PASS"
    }} else {{
        return "FAIL"
    }}
}}

// Loop with selection (repetition + selection constructs)
// Simulating 5 students' grades using constants
var counter = 0
while counter < {K2 - K1} {{
    if counter < {THRESHOLD - 15} {{
        student_score = {K3}
        print student_score
    }} else {{
        student_score = {K4}
        print student_score
    }}
    total_grade = total_grade + student_score
    counter = counter + 1
}}

// Function call with constants
var result = calculate_grade({K1}, {THRESHOLD})
print result

// Deliberate error case (will be caught by negative tests)
// var duplicate = 10
// var duplicate = 20  // This would cause redeclaration error

// Final state display
print "=== FINAL ACADEMIC SUMMARY ==="
print total_grade
print is_passing
print course_code
"""

# ========== NEGATIVE TESTS ==========
def negative_test_1_syntax_error():
    print("\n" + "="*70)
    print("NEGATIVE TEST 1: SYNTAX ERROR (Missing closing brace)")
    print("="*70)
    print("Student: Ivy Ankunda (676924)")
    
    bad_code = """
    var x = 10
    if x > 5 {
        print x
    // Missing closing brace
    """
    
    lexer = Lexer(bad_code)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    
    try:
        ast = parser.parse()
        print("FAIL: Syntax error not detected")
    except Exception as e:
        print(f"✅ SUCCESS: Syntax error caught - {e}")

def negative_test_2_binding_error():
    print("\n" + "="*70)
    print("NEGATIVE TEST 2: BINDING/SCOPE ERROR (Undefined variable)")
    print("="*70)
    print("Student: Ivy Ankunda (676924)")
    
    bad_code = """
    var student_name = "Ivy"
    print undefined_variable
    """
    
    lexer = Lexer(bad_code)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()
    interpreter = Interpreter()
    
    success = interpreter.run(ast)
    if not success:
        print(f"✅ SUCCESS: Binding error caught - variable 'undefined_variable' not declared")

def negative_test_3_runtime_error():
    print("\n" + "="*70)
    print("NEGATIVE TEST 3: RUNTIME ERROR (Division by zero using WEIGHT)")
    print("="*70)
    print("Student: Ivy Ankunda (676924)")
    
    bad_code = f"""
    var numerator = {K1}
    var denominator = {WEIGHT - WEIGHT}  // This will be 0
    var result = numerator / denominator
    print result
    """
    
    lexer = Lexer(bad_code)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()
    interpreter = Interpreter()
    
    success = interpreter.run(ast)
    if not success:
        print(f"✅ SUCCESS: Runtime error caught - division by zero")

# ========== MAIN EXECUTION ==========
def main():
    print("="*70)
    print("CDF LANGUAGE INTERPRETER - END SEMESTER PRACTICAL EXAM")
    print("="*70)
    print(f"Student Name: Ivy Ankunda")
    print(f"Registration Number: {REG_NUMBER}")
    print(f"File: cdflang_{REG_NUMBER}.py")
    print("-"*70)
    print(f"Personalized Constants (based on digits {a},{b},{c},{d} from reg number):")
    print(f"  K1 = 10 + {a} = {K1}")
    print(f"  K2 = 10 + {b} = {K2}")
    print(f"  K3 = 10 + {c} = {K3}")
    print(f"  K4 = 10 + {d} = {K4}")
    print(f"  THRESHOLD = {a} + {c} + 5 = {THRESHOLD}")
    print(f"  WEIGHT = {b} + {d} + 3 = {WEIGHT}")
    print(f"  TAG = '{TAG}' (iv from Ivy + da from Ankunda)")
    print("="*70)
    
    # PART 1: Front-end processing - Token Stream
    print("\n" + "="*70)
    print("PART 1: FRONT-END PROCESSING - TOKEN STREAM")
    print("="*70)
    
    sample_code = create_sample_program()
    lexer = Lexer(sample_code)
    tokens = lexer.tokenize()
    
    print(f"\nGenerated {len(tokens)} tokens from sample program:")
    print("-" * 50)
    for i, token in enumerate(tokens[:25]):  # Show first 25 tokens
        print(f"{i+1:3}. {token}")
    if len(tokens) > 25:
        print(f"... and {len(tokens)-25} more tokens")
    
    # PART 1b: Parse Tree/AST
    print("\n" + "="*70)
    print("PART 1b: FRONT-END PROCESSING - PARSE TREE (AST)")
    print("="*70)
    
    parser = Parser(tokens)
    ast = parser.parse()
    print("✅ Parsing successful! Abstract Syntax Tree generated.")
    print(f"   AST contains {len(ast.statements)} top-level statements")
    
    # PART 2: Symbol Table and Scope Model
    print("\n" + "="*70)
    print("PART 2: SYMBOL TABLE AND SCOPE MODEL")
    print("="*70)
    
    interpreter = Interpreter()
    print("\nExecuting program to build symbol table...")
    interpreter.run(ast)
    interpreter.symbol_table.display()
    
    # Show scope hierarchy
    print("\nScope Hierarchy (Lexical Scoping):")
    print("  ┌── global")
    for func_name in interpreter.functions:
        print(f"  │   └── func_{func_name}")
    if len(interpreter.functions) == 0:
        print("  │   └── (no user-defined functions)")
    
    # PART 3: Execution Output
    print("\n" + "="*70)
    print("PART 3: EXECUTION OUTPUT")
    print("="*70)
    
    # Re-run to show execution trace
    interpreter2 = Interpreter()
    print("\nProgram Output:")
    print("-" * 50)
    interpreter2.run(ast)
    
    # PART 4: Negative Tests
    print("\n" + "="*70)
    print("PART 4: NEGATIVE TESTS AND ROBUSTNESS EVIDENCE")
    print("="*70)
    
    negative_test_1_syntax_error()
    negative_test_2_binding_error()
    negative_test_3_runtime_error()
    
    # PART 5: Documentation and Integrity Trace
    print("\n" + "="*70)
    print("PART 5: INTEGRITY SIGNATURE")
    print("="*70)
    
    import hashlib
    fingerprint = hashlib.sha256(f"cdflang_{REG_NUMBER}_{TAG}_{K1}{K2}{K3}{K4}".encode()).hexdigest()[:16]
    
    signature = f"CDF:{fingerprint}|REG:{REG_NUMBER}|DOMAIN:StudentGradeManagement|TAG:{TAG}|IMPL:Python"
    print(f"\n{signature}")
    print("\n" + "="*70)
    print("✅ INTERPRETER EXECUTION COMPLETE - Ivy Ankunda (676924)")
    print("="*70)

if __name__ == "__main__":
    main()