s = input('Input: \n').strip( )
parts = s.split()
if len(parts) != 3:
    raise Exception('throws Exception //т.к. формат математической операции не удовлетворяет '
                    'заданию - два операнда и один оператор (+, -, /, *)')
a_str, op, b_str = parts
if not (a_str.isdigit() and b_str.isdigit()):
    raise Exception('throws Exception //т.к. строка не является математической операцией')
a = int(a_str)
b = int(b_str)
if not (1 <= a <= 10 and 1 <= b <= 10):
    raise Exception('Одно из чисел более заданного диапазона(1-10)')
if op not in ('+', '-', '*', '/'):
    raise Exception('throws Exception //т.к. формат математической операции не удовлетворяет '
                    'заданию - два операнда и один оператор (+, -, /, *)')
if op == '+':
    result = a + b
elif op == '-':
    result = a - b
elif op == '*':
    result = a * b
else:
    result = a // b
print(f'Output: \n{result}')