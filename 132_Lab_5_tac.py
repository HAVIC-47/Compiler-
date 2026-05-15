def precedence(op):
    if op in ('+', '-'):
        return 1
    if op in ('*', '/', '%'):
        return 2
    if op == '^':
        return 3
    return 0


def is_operand(tok):
    return tok.isalnum()


def tokenize(exp):
    tokens = []
    i = 0
    exp = exp.replace(' ', '')
    while i < len(exp):
        c = exp[i]
        if c.isalnum():
            j = i
            while j < len(exp) and exp[j].isalnum():
                j += 1
            tokens.append(exp[i:j])
            i = j
        else:
            tokens.append(c)
            i += 1
    return tokens


def infix_to_postfix(exp):
    tokens = tokenize(exp)
    stack = []
    output = []
    for tok in tokens:
        if is_operand(tok):
            output.append(tok)
        elif tok == '(':
            stack.append(tok)
        elif tok == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop() 
        else:
            while stack and stack[-1] != '(' and precedence(tok) <= precedence(stack[-1]):
                output.append(stack.pop())
            stack.append(tok)
    while stack:
        output.append(stack.pop())
    return output


def tac_gen(postfix):
    stack = []
    tac = []
    count = 1
    for tok in postfix:
        if is_operand(tok):
            stack.append(tok)
        else:
            op2 = stack.pop()
            op1 = stack.pop()
            t = f"t{count}"
            tac.append(f"{t} = {op1} {tok} {op2}")
            stack.append(t)
            count += 1
    return tac


def run(exp):
    print(f"Infix:   {exp}")
    post = infix_to_postfix(exp)
    print(f"Postfix: {' '.join(post)}")
    print("TAC:")
    for i, line in enumerate(tac_gen(post), 1):
        print(f"  ({i}) {line}")
    print()


if __name__ == "__main__":
    run("a+b*c/d")
    run("(a+b)*(c-d)")
    run("a+b*c-d/e")
    try:
        user_exp = input("Enter expression: ").strip()
        if user_exp:
            run(user_exp)
    except EOFError:
        pass
