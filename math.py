import pygame
import pygame.gfxdraw

import sys

def init():
    global functions_map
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

    #pygame.K_0-9 is 48-57

    48: input_zero,
    49: input_one,
    50: input_two,
    51: input_three,
    52: input_four,
    53: input_five,
    54: input_six,
    55: input_seven,
    56: input_eight,
    57: input_nine,
    
    }

    screen = pygame.display.set_mode((600, 600))
    clock = pygame.time.Clock()
    global font
    font = "assets/fonts/font.ttf"
    global var_font_size,num_font_size,oppo_font_size
    var_font_size = 23
    num_font_size = 25
    oppo_font_size = 21

    return clock, screen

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

def find_hcf_of_list(numbers):
    if not numbers:
        return 0
    
    # Start by finding the HCF of the first two numbers
    current_hcf = numbers[0]
    for num in numbers[1:]:
        current_hcf = hcf(current_hcf, num)
        
        # Optimization: If HCF becomes 1, it can't get any lower
        if current_hcf == 1:
            break
            
    return current_hcf

def lcm(a, b):
    return a * b // hcf(a, b)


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

def simplify_surd(n):
    largest_square = 1

    i = 1
    while i * i <= n:
        square = i * i
        if n % square == 0:
            largest_square = square
        i += 1

    outside = int(largest_square ** 0.5)
    inside = n // largest_square

    return outside, inside


def isqrt(n):
    if n < 0:
        raise ValueError("square root of negative number")

    low = 0
    high = n

    while low <= high:
        mid = (low + high) // 2
        square = mid * mid

        if square == n:
            return mid
        elif square < n:
            low = mid + 1
        else:
            high = mid - 1

    return high

def quadratic_equation_solver(a, b, c):
    if a == 0:
        raise ValueError("a cannot be 0 in a quadratic equation")

    discriminant = b * b - 4 * a * c
    denom = 2 * a

    sqrt_symbol = "\u221A"

    # Perfect square / irrational real roots
    if discriminant >= 0:
        root = isqrt(discriminant)

        # Perfect square discriminant
        if root * root == discriminant:
            results = []

            for sign in (1, -1):
                num = -b + sign * root
                frac = make_frac(num, denom)
                results.append(frac_to_str(frac))

            return results

        # Irrational roots
        outside, inside = simplify_surd(discriminant)

        b_s = b
        outside_s = outside
        denom_s = denom

        common = find_hcf_of_list([
            abs(b_s),
            abs(outside_s),
            abs(denom_s)
        ])

        b_s //= common
        outside_s //= common
        denom_s //= common

        if outside_s == 1:
            surd = f"{sqrt_symbol}{inside}"
        else:
            surd = f"{outside_s}{sqrt_symbol}{inside}"

        if denom_s == 1:
            return [
                f"{-b_s} + {surd}",
                f"{-b_s} - {surd}"
            ]

        return [
            f"(-{b_s} + {surd})/{denom_s}",
            f"(-{b_s} - {surd})/{denom_s}"
        ]

    # Complex roots
    outside, inside = simplify_surd(-discriminant)

    b_s = b
    outside_s = outside
    denom_s = denom

    common = find_hcf_of_list([
        abs(b_s),
        abs(outside_s),
        abs(denom_s)
    ])

    b_s //= common
    outside_s //= common
    denom_s //= common

    if inside == 1:
        imag = f"{outside_s if outside_s != 1 else ''}i"
    else:
        imag = f"{outside_s if outside_s != 1 else ''}{sqrt_symbol}{inside}i"

    real = make_frac(-b_s, denom_s)
    real_str = frac_to_str(real)

    if real == (0, 1):
        if denom_s == 1:
            return [
                imag,
                f"-{imag}"
            ]

        return [
            f"{imag}/{denom_s}",
            f"-{imag}/{denom_s}"
        ]

    if denom_s == 1:
        return [
            f"{real_str} + {imag}",
            f"{real_str} - {imag}"
        ]

    return [
        f"{real_str} + ({imag}/{denom_s})",
        f"{real_str} - ({imag}/{denom_s})"
    ]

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

def draw_rounded_rect(screen, rect, colour, radius):
    rect = pygame.Rect(rect)
    colour = pygame.Color(colour)
    
    #rects
    pygame.draw.rect(screen, colour, (rect.x + radius, rect.y, rect.width - 2 * radius, rect.height))
    pygame.draw.rect(screen, colour, (rect.x, rect.y + radius, rect.width, rect.height - 2 * radius))
    
    # corners coords
    corners = [
        (rect.x + radius, rect.y + radius),
        (rect.right - radius - 1, rect.y + radius),
        (rect.x + radius, rect.bottom - radius - 1),
        (rect.right - radius - 1, rect.bottom - radius - 1),
    ]
    
    #  circle on corners and fill on each corner
    for cx, cy in corners:
        pygame.gfxdraw.aacircle(screen, cx, cy, radius, colour)
        pygame.gfxdraw.filled_circle(screen, cx, cy, radius, colour)

def get_buttons(mouse_pos, screen):
    #20 border

    buttons = [

        # borders
        {'rect': pygame.Rect(0, 580, 600, 20), 'colours': {'default': (211, 211, 211)}, 'name': 'border1'}, 
        {'rect': pygame.Rect(580, 0, 20, 600), 'colours': {'default': (211, 211, 211)}, 'name': 'border2'},
        {'rect': pygame.Rect(0, 0, 20, 600), 'colours': {'default': (211, 211, 211)}, 'name': 'border3'},
        {'rect': pygame.Rect(0, 0, 600, 20), 'colours': {'default': (211, 211, 211)}, 'name': 'border4'},


        # actions
        {'rect': pygame.Rect(25, 30, 100, 50), 'colours': {'default': (128, 164, 173), 'hover': (157, 188, 196)}, 'name': 'simultaneous', 'border_radius': 24, 'font_size': 14},
        {'rect': pygame.Rect(130, 30, 100, 50), 'colours': {'default': (128, 164, 173), 'hover': (157, 188, 196)}, 'name': 'trig', 'border_radius': 24, 'font_size': 19},

        # operations
        {'rect': pygame.Rect(25, 90, 100, 50), 'colours': {'default': (128, 164, 173), 'hover': (157, 188, 196)}, 'name': '\u00D7', 'border_radius': 24, 'font_size': oppo_font_size},
        {'rect': pygame.Rect(130, 90, 100, 50), 'colours': {'default': (128, 164, 173), 'hover': (157, 188, 196)}, 'name': '\u00F7', 'border_radius': 24, 'font_size': oppo_font_size},


        #variables
        {'rect': pygame.Rect(25, 150, 100, 50), 'colours': {'default': (128, 164, 173), 'hover': (157, 188, 196)}, 'name': 'x', 'border_radius': 24, 'font_size': var_font_size},
        {'rect': pygame.Rect(130, 150, 100, 50), 'colours': {'default': (128, 164, 173), 'hover': (157, 188, 196)}, 'name': 'y', 'border_radius': 24, 'font_size': var_font_size},


        ]
    
    # numbers
    for number in range(1,6):
        buttons.append({'rect': pygame.Rect((40 + ((number-1)*105)), 525, 100, 50), 'colours': {'default': (102, 153, 204), 'hover': (173, 216, 230)}, 'name': str((number + 5)%10), 'border_radius': 24, 'font_size': num_font_size},)
        buttons.append({'rect': pygame.Rect((40 + ((number-1)*105)), 470, 100, 50), 'colours': {'default': (102, 153, 204), 'hover': (173, 216, 230)}, 'name': str(number), 'border_radius': 24, 'font_size': num_font_size},)

    #draw and draw text
    for button in buttons:
        if 'border_radius' in button:
            draw_rounded_rect(screen, button['rect'], button['colours']['hover'] if (button['rect'].collidepoint(mouse_pos) and ('hover' in button['colours'])) else button['colours']['default'], button['border_radius'])
        else:
            pygame.draw.rect(screen, button['colours']['hover'] if (button['rect'].collidepoint(mouse_pos) and ('hover' in button['colours'])) else button['colours']['default'], button['rect'])
        if 'border' not in button['name'] and 'font_size' in button: 
            text_font = pygame.font.Font(font, button['font_size'])
            text_surface = text_font.render(button['name'], True, (255,255,255))
            text_rect = text_surface.get_rect(center=button['rect'].center)
            screen.blit(text_surface, text_rect) 
            
    
    return buttons

def do_action(action):
    functions_map[action]()


def loop(clock, screen):
    dt = clock.tick(60)
    buttons = []
    exit_condition = False
    while True:
        screen.fill((255, 255, 255))
        mouse_pos = pygame.mouse.get_pos()

        buttons = get_buttons(mouse_pos, screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_condition = True
                break
            if event.type == pygame.MOUSEBUTTONDOWN:
                for button in buttons:
                    if button['rect'].collidepoint(event.pos):
                        func = functions_map.get(button['name'])
                        if callable(func):
                            func()
                    
            if event.type == pygame.KEYDOWN:
                if pygame.K_0 <= event.key <= pygame.K_9:
                    do_action(event.key)   

        if exit_condition:
            break

        pygame.display.flip()

    end()

def main():
    pygame.init()

    clock, screen = init()
    
    loop(clock, screen)


def end():
    pygame.quit()
    sys.exit()


main()



