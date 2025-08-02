from sympy import symbols, solve
from sympy.parsing.sympy_parser import parse_expr
import re

equation_string = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', input("Type equation (use 'x' as variable): "))

# Define the symbolic variable 'x'
x = symbols('x')

# Split the equation string at the equals sign
lhs_str, rhs_str = equation_string.split('=')

# Parse the left-hand and right-hand sides into symbolic expressions
lhs_expr = parse_expr(lhs_str.strip(), local_dict={'x': x})
rhs_expr = parse_expr(rhs_str.strip(), local_dict={'x': x})

# Create the equation for sympy to solve in the form of `expression = 0`
equation = lhs_expr - rhs_expr

# Solve the equation for the variable 'x'
solutions = solve(equation, x)

if solutions:
    print(f"Decimal approximation: x = {solutions[0].evalf()}")
else:
    print("No solution found.")
