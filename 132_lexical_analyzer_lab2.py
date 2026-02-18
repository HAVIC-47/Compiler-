import re

keywords = {
    "if", "else", "while", "for", "int", "float", "char",
    "double", "void", "return", "break", "continue"
}
punc_list = {";", ",", ":"}
arithmetic_ops = {"+", "-", "*", "/", "="}
logical_ops = {">", "<", ">=", "<=", "==", "!="}
parenthesis_list = {"(", ")", "{", "}", "[", "]"}

try:
    with open("input.txt", "r") as f:
        code = f.read()
        print("C Code:")
        print(code)
        print("\n" + "="*50 + "\n")
except FileNotFoundError:
    print("Error: File 'input.txt' not found!")
    import sys
    sys.exit(1)

code = re.sub(r'[ \t]+', ' ', code)
code = re.sub(r'\n', '\n', code)
code = re.sub(r'//.*', '', code)
code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL)

token_pattern = r'[a-zA-Z_][a-zA-Z0-9_]*|\d+\.\d+|\d+|>=|<=|==|!=|[,:;\(\)\{\}\[\]+\-\*/=><]'
tok_list = re.findall(token_pattern, code)

token_class = {
    "keyword": [],
    "identifier": [],
    "constant": [],
    "arithmetic": [],
    "logical": [],
    "punctuation": [],
    "parenthesis": []
}

for tok in tok_list:
    if tok in keywords:
        if tok not in token_class["keyword"]:
            token_class["keyword"].append(tok)
    elif tok in punc_list:
        if tok not in token_class["punctuation"]:
            token_class["punctuation"].append(tok)
    elif tok in arithmetic_ops:
        if tok not in token_class["arithmetic"]:
            token_class["arithmetic"].append(tok)
    elif tok in logical_ops:
        if tok not in token_class["logical"]:
            token_class["logical"].append(tok)
    elif tok in parenthesis_list:
        if tok not in token_class["parenthesis"]:
            token_class["parenthesis"].append(tok)
    elif re.match(r'^\d+\.\d+$', tok) or re.match(r'^\d+$', tok):
        if tok not in token_class["constant"]:
            token_class["constant"].append(tok)
    elif re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', tok):
        if tok not in token_class["identifier"]:
            token_class["identifier"].append(tok)

output_names = {
    "keyword": "Keyword",
    "identifier": "Identifier",
    "constant": "Constant",
    "arithmetic": "Arithmetic Operator",
    "logical": "Logical Operator",
    "punctuation": "Punctuation",
    "parenthesis": "Parenthesis"
}

for key in ["keyword", "identifier", "constant", "arithmetic", "logical", "punctuation", "parenthesis"]:
    values = token_class[key]
    if values:
        name = output_names[key]
        values.sort()
        print(f"{name} ({len(values)}): {', '.join(values)}")
