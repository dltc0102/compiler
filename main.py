"""
Make a Compiler for LLVM from source code python.
"""
from typing import List, Dict, Tuple, Any, Optional
import sys, re

program_file = sys.argv[1]

# Lex
# Scans the pure HLL code line by line
# Takes lexemes as input and produces tokens
# Types of Tokens: Identifier, Operator, Constants, Keyword, Literals (str), Punctuators, Special Characters (_)

class Token:
    def __init__(self, type: str, value: str, line: int):
        self.type = type
        self.value = value
        self.line = line

    def __repr__(self):
        return f"Token({self.type}, '{self.value}', line:{self.line})"

class Lexer:
    def __init__(self, source_code: str):
        self.source_code = source_code
        self.tokens: List[Token] = []
        self.current_line = 1

        self.token_patterns = [
            ('KEYWORD', r'\b(import|from|def|class|if|else|elif|for|while|return|in|is|and|or|not|None|True|False)\b'),
            ('IDENTIFIER', r'[a-zA-Z_][a-zA-Z0-9_]*'),
            ('NUMBER', r'\b\d+(\.\d+)?\b'),
            ('STRING', r'\"\"\"(.*?)\"\"\"|\'\'\'(.*?)\'\'\'|"(.*?)"|\'(.*?)\''),
            ('OPERATOR', r'[+\-*/%=]|==|!=|<=|>=|<|>'),
            ('PUNCTUATOR', r'[(),:.;\[\]{}]'),
            ('WHITESPACE', r'\s+'),
            ('COMMENT', r'#.*'),
        ]

    def tokenize(self) -> List[Token]:
        lines = self.source_code.split('\n')

        for line_num, line in enumerate(lines, 1):
            self.current_line = line_num
            self.tokenize_line(line)

        return self.tokens

    def tokenize_line(self, line: str):
        position = 0
        while position < len(line):
            match = None
            for token_type, pattern in self.token_patterns:
                regex = re.compile(pattern)
                match = regex.match(line, position)
                if match:
                    value = match.group(0)

                    if token_type in ['WHITESPACE', 'COMMENT']:
                        position = match.end()
                        break

                    if token_type == 'STRING' and ('"""' in value or "'''" in value):
                        pass

                    self.tokens.append(Token(token_type, value, self.current_line))
                    position = match.end()
                    break

            if not match:
                print(f"Lexer error: Unexpected character '{line[position]}' at line {self.current_line}")
                position += 1

class Parser:
    def __init__(self, info):
        self.info = info

class SemanticsChecker:
    def __init__(self, input):
        self.input = input


def main():
    with open(program_file, 'r') as pf:
        source_code = pf.read()

    print("=== LEXICAL ANALYSIS ===")
    lexer = Lexer(source_code)
    tokens = lexer.tokenize()

    for token in tokens:
        print(token)

    print(f"\nTotal tokens: {len(tokens)}")



# Parse

# Semantics Checker

# Compile

if __name__ == "__main__":
    main()
