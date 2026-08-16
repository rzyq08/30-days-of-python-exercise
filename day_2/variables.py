#'Day 2: 30 Days of python programming'

#Level_1
first_name = 'Raziq'
last_name = 'Arfa'
full_name = 'Raziq Arfa'
country = 'Canada'
city = 'Ottawa'
age = 18
year = 2008
is_married = False
is_true = True
is_light_on = True
x, y, z = 'x', 'y', 'z'

#Level_2
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(x))
print(type(y))
print(type(z))

print(len(first_name))
print(len(first_name) == len(last_name))
num_one, num_two = 5, 4
total = num_one + num_two
diff = num_two - num_one
product = num_two * num_one
division = num_one / num_two
remainder = num_one % num_two
exp = num_one ** num_two
floor_division = num_one // num_two
radius = 30
area_of_circle = 3.14 * radius**2
circum_of_circle = 2*3.14*radius

radius_in = input('Enter radius: ')
area_of_circle_out = 3.14 * float(radius_in)**2

first_name_in = input('Enter first name: ')
last_name_in = input('Enter last name: ')
country_in = input('Enter country: ')
age_in = int(input('Enter age: '))