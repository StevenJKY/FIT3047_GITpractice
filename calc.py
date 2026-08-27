def compute(expression):
    """Perform simple arithmetic encoded in an input string."""

    num0, operator, num1 = expression.split(' ')
    num0, num1 = int(num0), int(num1)

    if operator == '+':
        return num0 + num1
    elif operator == '-':
        return num0 - num1
    elif operator == '*':
        return num0 * num1
    elif operator == '/':
        return num0 / num1
    else:
        print('unknown operator!')
        return None