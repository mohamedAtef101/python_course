#=============================
#               LVL1
# ============================

#   1)
# print('my name is Atef')
# print('my favourite tool is Python')

#   2)
# name = 'Atef'
# city = 'Bani Suef'
# age = 24
# print(f'name is {name}, my city is {city} and I am {age}')

#   3)
# print(type(42))
# print(type(3.14))
# print(type(42))
# print(type(True))
# print(type(None))

#   4)
# unit_price = float(input('Enter the unit price: '))
# qty = int(input('Enter the quantity: '))
# total = unit_price * qty
# print(f'total price is {total}')

#===================================================
#                   LVL 2
#===================================================

#   5)
# degrees_in_c = int(input('Enter the degrees in celsius: '))
# degrees_in_f = (degrees_in_c *9/5) + 32
# print(f'degrees in fahrenheit is {degrees_in_f:.2f}')

#   6)
# seconds = int(input('Enter the number of seconds: '))
# remaining_seconds = seconds % 60
# minutes = (seconds // 60) 
# hours = (minutes // 60) 
# print(f'hours: {hours}, minutes: {minutes}, seconds: {remaining_seconds}')

#   7)
# bytes_per_value = 5
# rows = int(input('Enter the number of rows: '))
# columns = int(input('Enter the number of columns: '))
# storage = rows * columns * bytes_per_value
# print(f'storage is: {storage}')

#   8)
# print(first_name) # Name Error
# print('5' + 5) # Type Error
# x = int('3.5') # Value Error


#===================================================
#                   LVL 3
#===================================================

#   9)
# records_read = int(input('How many records read: '))
# records_rejected = int(input('How many records rejected: '))
# success_rate = (records_read / (records_read + records_rejected)) *100
# is_healthy = success_rate >= 95
# print(f'success rate: {success_rate:.2f}, Is the pipeline healthy? {is_healthy}')


#   10)
# in REPL 
# int(42)
# int(3.14)
# int('abc')
# float(42)
# float(3.14)
# float('abc')

#   11)
# size_in_bytes = int(input('Enter the size in bytes: '))
# size_in_KB = size_in_bytes / 1024
# size_in_MB = size_in_KB / 1024
# size_in_GB = size_in_MB / 1024
# print(f'the size in KB: {size_in_KB}, the size in MB: {size_in_MB}, the size in GB: {size_in_GB}')

#===================================================
#                   LVL 3
#===================================================

#   12)
# uncleaned_txt = "  Alice , 29 , 54000.50 "
# txt = uncleaned_txt.split(',')
# name = txt[0].strip()
# age = txt[1].strip()
# salary = txt[2].strip()
# print(f'name: {name}, age: {age}, salary: {salary}')

#   13)

# start_tb = float(input("Enter start size in (TB): "))
# growth_rate = float(input("Enter monthly growth rate (%): "))
# months = int(input("Enter number of months: "))

# growth_factor = 1 + growth_rate / 100

# projected_size = start_tb * (growth_factor ** months)

# print(f"Projected size after {months} months: {projected_size:,.2f} TB")

#   14)
employees = ["  Alice , 29 , 54000.50 ", "  Mohamed , 24 ,", "  ahmed , 25 ,"]
for value in employees:
    
    employee = value.split(',')
    name = employee[0].strip()
    age = employee[1].strip()
    salary = employee[2].strip()

    if bool(salary) == False:
        salary = None
    print(f'name: {name}, age: {age}, salary: {salary}')
    

