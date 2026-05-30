import pygame
import sys

def is_unsigned_int(n):
    return isinstance(n, int) and n >= 0

def is_prime(n):
    if not is_unsigned_int(n) or n <= 1:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True

def prime_factorise(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors
        
def hcf(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    return a * b // hcf(a, b)

def sqrt(n):
    if n == 0:
        return ['0']
    
    root = abs(n) ** 0.5
  
    if root.is_integer():
        root = int(root)
        
    if n < 0:
        if root == 1:
            return ['i', '-i']
        return [f'{root}i', f'-{root}i']
    else:
        return [f'{root}', f'-{root}']

def make_frac(n, d):
    if d == 0:
        raise ZeroDivisionError("denominator cannot be 0")

    sign = -1 if (n * d) < 0 else 1
    n, d = abs(n), abs(d)

    g = hcf(n, d)
    n //= g
    d //= g

    return (sign * n, d)

def frac_to_str(f):
    n, d = f
    if d == 1:
        return str(n)
    return f"{n}/{d}"

def quadratic_equation_solver(a, b, c):
    discriminant = b*b - 4*a*c

    results = []

    denom = 2 * a

    # REAL ROOTS
    if discriminant >= 0:
        root = int(discriminant ** 0.5)  # still integer assumption case

        for sign in (1, -1):
            num = -b + sign * root
            frac = make_frac(num, denom)
            results.append(frac_to_str(frac))

    # COMPLEX ROOTS
    else:
        root = int((-discriminant) ** 0.5)

        real = make_frac(-b, denom)
        imag = make_frac(root, denom)

        real_str = frac_to_str(real)
        imag_str = frac_to_str(imag) + "i"

        if real == (0, 1):
            results = [imag_str, "-" + imag_str]
        else:
            results = [
                f"{real_str} + {imag_str}",
                f"{real_str} - {imag_str}"
            ]

    return results


def factorial(n):
    if not is_unsigned_int(n):
        return False
    if n == 0:
        return 1
    if n == 1:
        return 1
    return (factorial(n-1) * n)


def parse_math_value_to_frac(s):
    """Convert input string like '3*4/5' into a custom fraction tuple (num, den)."""
    s = s.strip().rstrip('*').lstrip('*')
    if not s or s == '+': return (1, 1)
    if s == '-': return (-1, 1)
    
    # Handle explicit fraction notation
    if '/' in s:
        num_str, denom_str = s.split('/')
        n1, d1 = parse_math_value_to_frac(num_str) if num_str else (1, 1)
        n2, d2 = parse_math_value_to_frac(denom_str) if denom_str else (1, 1)
        # Fraction division: (n1/d1) / (n2/d2) = (n1*d2) / (d1*n2)
        return make_frac(n1 * d2, d1 * n2)
        
    # Handle multiplication notation
    if '*' in s:
        parts = s.split('*')
        n_total, d_total = 1, 1
        for p in parts:
            n, d = parse_math_value_to_frac(p)
            n_total *= n
            d_total *= d
        return make_frac(n_total, d_total)
        
    # Standard base integers or floats turned to fractions
    if '.' in s:
        # Convert simple decimal input safely to integer fractions
        num_decimals = len(s.split('.')[1])
        multiplier = 10 ** num_decimals
        return make_frac(int(float(s) * multiplier), multiplier)
        
    return make_frac(int(s), 1)

def frac_add(f1, f2):
    """Adds two fraction tuples: (n1/d1) + (n2/d2)"""
    return make_frac(f1[0] * f2[1] + f2[0] * f1[1], f1[1] * f2[1])

def frac_sub(f1, f2):
    """Subtracts two fraction tuples: (n1/d1) - (n2/d2)"""
    return make_frac(f1[0] * f2[1] - f2[0] * f1[1], f1[1] * f2[1])

def frac_mul(f1, f2):
    """Multiplies two fraction tuples: (n1/d1) * (n2/d2)"""
    return make_frac(f1[0] * f2[0], f1[1] * f2[1])

def frac_div(f1, f2):
    """Divides two fraction tuples: (n1/d1) / (n2/d2)"""
    return make_frac(f1[0] * f2[1], f1[1] * f2[0])

def parse_equation(eq_str, vars_list):
    """Parses equation strings into exact integer fraction tuples using pure math rules."""
    eq_str = eq_str.replace(" ", "")
    
    # Intelligently isolate negative signs so split works safely
    formatted = ""
    for i, char in enumerate(eq_str):
        if char == '-' and i > 0 and eq_str[i-1] not in ('+', '-', '*', '=', '/'):
            formatted += '+-'
        else:
            formatted += char
            
    left, right = formatted.split('=')
    
    def get_terms(side_str):
        parts = [p for p in side_str.split('+') if p]
        coeffs = {v: (0, 1) for v in vars_list}
        constant = (0, 1)
        
        for part in parts:
            found_var = next((v for v in vars_list if v in part), None)
            if found_var:
                coeff_str = part.replace(found_var, '')
                # Isolate standard variables, fractions, and explicit multiplies
                if coeff_str == '' or coeff_str == '+':
                    val = (1, 1)
                elif coeff_str == '-':
                    val = (-1, 1)
                elif coeff_str.startswith('/'):
                    n, d = parse_math_value_to_frac(coeff_str[1:])
                    val = make_frac(d, n) # Reciprocal for division
                else:
                    val = parse_math_value_to_frac(coeff_str)
                coeffs[found_var] = frac_add(coeffs[found_var], val)
            else:
                constant = frac_add(constant, parse_math_value_to_frac(part))
        return coeffs, constant

    left_coeffs, left_const = get_terms(left)
    right_coeffs, right_const = get_terms(right)
    
    # Collect matching terms across the equality bounds
    final_coeffs = {v: frac_sub(left_coeffs[v], right_coeffs[v]) for v in vars_list}
    final_const = frac_sub(right_const, left_const)
    return final_coeffs, final_const

def solve_simultaneous(eq1, eq2):
    vars_set = {char for char in (eq1 + eq2) if char.isalpha()}
    vars_list = sorted(list(vars_set))
    
    if len(vars_list) != 2:
        return f"Error: Requires exactly 2 variables. Found: {vars_list}"
    
    v1, v2 = vars_list
    c1, const1 = parse_equation(eq1, vars_list)
    c2, const2 = parse_equation(eq2, vars_list)
    
    a1, b1 = c1[v1], c1[v2]
    a2, b2 = c2[v1], c2[v2]
    
    # Cramer's Rule via Fraction Operations
    # determinant = (a1 * b2) - (a2 * b1)
    det = frac_sub(frac_mul(a1, b2), frac_mul(a2, b1))
    
    if det[0] == 0:
        return "No unique solution exists."
        
    # sol_v1 = ((const1 * b2) - (const2 * b1)) / det
    num_v1 = frac_sub(frac_mul(const1, b2), frac_mul(const2, b1))
    sol_v1 = make_frac(num_v1[0] * det[1], num_v1[1] * det[0])
    
    # sol_v2 = ((a1 * const2) - (a2 * const1)) / det
    num_v2 = frac_sub(frac_mul(a1, const2), frac_mul(a2, const1))
    sol_v2 = make_frac(num_v2[0] * det[1], num_v2[1] * det[0])
    
    # Uses your built-in custom fraction formatter string output
    return {v1: frac_to_str(sol_v1), v2: frac_to_str(sol_v2)}


def solve_simultaneous_screen():
    print("simultaneous button pressed")
    pass

#number funcs
def input_one():
    print("1 button pressed")
    pass
def input_two():
    print("2 button pressed")
    pass
def input_three():
    print("3 button pressed")
    pass
def input_four():
    print("4 button pressed")
    pass
def input_five():
    print("5 button pressed")
    pass
def input_six():
    print("6 button pressed")
    pass
def input_seven():
    print("7 button pressed")
    pass
def input_eight():
    print("8 button pressed")
    pass
def input_nine():
    print("9 button pressed")
    pass
def input_zero():
    print("0 button pressed")
    pass


def button_handling(action, buttons, event, name):
    for button in buttons:
        if button.get('name') == name:
            if button['rect'].collidepoint(event.pos):
                # button is pressed
                action()

def get_buttons(mouse_pos, screen):
    #20 border
    buttons = [

        # borders
        {'rect': pygame.Rect(0, 580, 600, 20), 'colours': {'default': (211, 211, 211)}, 'name': 'border1'}, 
        {'rect': pygame.Rect(580, 0, 20, 600), 'colours': {'default': (211, 211, 211)}, 'name': 'border2'},
        {'rect': pygame.Rect(0, 0, 20, 600), 'colours': {'default': (211, 211, 211)}, 'name': 'border3'},
        {'rect': pygame.Rect(0, 0, 600, 20), 'colours': {'default': (211, 211, 211)}, 'name': 'border4'},


        # actions
        {'rect': pygame.Rect(25, 30, 100, 50), 'colours': {'default': (128, 164, 173), 'hover': (157, 188, 196)}, 'name': 'simultaneous', 'border_radius': 25},

        # operations

        


        ]
    
    # numbers
    for number in range(1,6):
        buttons.append({'rect': pygame.Rect((40 + ((number-1)*105)), 525, 100, 50), 'colours': {'default': (102, 153, 204), 'hover': (173, 216, 230)}, 'name': str((number + 5)%10), 'border_radius': 25},)
        buttons.append({'rect': pygame.Rect((40 + ((number-1)*105)), 470, 100, 50), 'colours': {'default': (102, 153, 204), 'hover': (173, 216, 230)}, 'name': str(number), 'border_radius': 25},)

    for button in buttons:
        pygame.draw.rect(screen, button['colours']['hover'] if (button['rect'].collidepoint(mouse_pos) and ('hover' in button['colours'])) else button['colours']['default'], button['rect'], border_radius=button['border_radius'] if ('border_radius' in button) else 0)
        if 'border' not in button['name']:
            text_surface = font.render(button['name'], True, (255,255,255))
            text_rect = text_surface.get_rect(center=button['rect'].center)
            screen.blit(text_surface, text_rect) 
            
    
    return buttons


def loop(clock, screen, functions_map):
    dt = clock.tick(60)
    buttons = []
    exit_condition = False
    while True:
        screen.fill((255, 255, 255))
        mouse_pos = pygame.mouse.get_pos()

        buttons = get_buttons(mouse_pos, screen)

        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_condition = True
                break
            if event.type == pygame.MOUSEBUTTONDOWN:
                for button in buttons:
                    name = button['name']
                    func = functions_map.get(name)
                    button_handling(func, buttons, event, name)
                

        if exit_condition:
            break

        pygame.display.flip()

    end()

def end():
    pygame.quit()
    sys.exit()

def init():
    functions_map = {
    'simultaneous': solve_simultaneous_screen,
    '1': input_one,
    '2': input_two,
    '3': input_three,
    '4': input_four,
    '5': input_five,
    '6': input_six,
    '7': input_seven,
    '8': input_eight,
    '9': input_nine,
    '0': input_zero,
    }

    screen = pygame.display.set_mode((600, 600))
    clock = pygame.time.Clock()
    global font
    font = pygame.font.Font("assets/fonts/font.ttf", 13)

    return clock, screen, functions_map

def main():
    '''print("Quadratic: 2x^2 - 3x - 5. ANSWER: ", quadratic_equation_solver(2, -3, -5))
    print("Factorial of 5 ANSWER: ", factorial(5))
    print("HCF of 12, 30 ANSWER: ", hcf(12, 30))
    print("LCM of 9, 25 ANSWER: ", lcm(9, 25))

    print("\nsimultaneous equations:\n")

    print("1: (a=b+3, a+b=90):", solve_simultaneous('a = b + 3', 'a + b = 90'))
    print("2: (2b+a=10, a/2-b=-1):", solve_simultaneous('2b + a = 10', 'a/2 - b = -1'))
    print("3: (3*x/4+y=12, 2x-3y=5):", solve_simultaneous('3*x/4 + y = 12', '2x - 3y = 5'))'''
    pygame.init()

    clock, screen, functions_map = init()
    
    loop(clock, screen, functions_map)


main()

