def add_two_numbers(a, b):
    sum = a + b
    return sum
print(add_two_numbers(3, 5))

def area_of_circle(r):
    pi = 3.14
    area = pi * (r ** 2)
    return area
print(area_of_circle(10))

def sum_of_all_numbers(n):
    sum = 0
    for i in range(n + 1):
        sum += i
    return sum
print(sum_of_all_numbers(100))

def convert_celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit
print(convert_celsius_to_fahrenheit(37))

def check_season(month):
    if month in ['September', 'October', 'November']:
        return 'Autumn'
    elif month in ['December', 'January', 'February']:
        return 'Winter'
    elif month in ['March', 'April', 'May']:
        return 'Spring'
    elif month in ['June', 'July', 'August']:
        return 'Summer'
    else:
        return 'Invalid month'
print(check_season('October'))

def calculate_slope(x1, y1, x2, y2):
    slope = (y2 - y1) / (x2 - x1)
    return slope
print(calculate_slope(2, 3, 10, 8))

def solve_quadratic_eqn(a, b, c):
    discriminant = b**2 - 4*a*c
    if discriminant > 0:
        root1 = (-b + discriminant**0.5) / (2*a)
        root2 = (-b - discriminant**0.5) / (2*a)
        return (root1, root2)
    elif discriminant == 0:
        root = -b / (2*a)
        return (root,)
    else:
        return 'No real roots'
print(solve_quadratic_eqn(1, -3, 2))

def print_list(items):
    for item in items:
        print(item)
print_list(['Python', 'JavaScript', 'C++', 'Java'])

def reverse_list(items):
    return items[::-1]
print(reverse_list([1, 2, 3, 4, 5]))

def capitalize_list_items(items):
    return [item.capitalize() for item in items]
print(capitalize_list_items(['python', 'java', 'c++', 'javaScript']))


food_stuffs = ['apple', 'banana', 'cherry']
def add_item(items, item):
    items.append(item)
    return items
print(add_item(food_stuffs, 'date'))

def remove_item(items, item):
    items.remove(item)
    return items
print(remove_item(food_stuffs, 'banana'))

def sum_of_numbers(*num):
    total = 0
    for n in num:
        total += n
    return total
print(sum_of_numbers(5, 10, 15))  

def generate_even_numbers(n):
    even_numbers = []
    for i in range(n + 1):
        if i % 2 == 0:
            even_numbers.append(i)
    return even_numbers
print(generate_even_numbers(20))
