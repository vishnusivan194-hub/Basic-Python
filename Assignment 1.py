#1
#first_number = int(input("Enter the first number: "))
#second_number = int(input("Enter the second number: "))
#sum = first_number + second_number
#print(sum)

#2
#print("Welcome to the program. Enter 2 positive numbers.")
#Num1 = float(input("Enter the first number: "))
#Num2 = float(input("Enter the second number: "))
#Average = (Num1 + Num2) / 2
#print(Average)

#3
#l=int(input("Enter length: "))
#b=int(input("Enter breadth: "))
#areaofrectangle=l*b
#print(areaofrectangle)

#4
#a=int(input("Enter value of a: "))
#b=int(input("Enter value of b: "))
#if a>b:
#    print('a is larger')
#else:
#    print('b is larger')

#5
#a=int(input("Enter value of a: "))
#b=int(input("Enter value of b: "))
#c=int(input("Enter value of c: "))
#if a>b:
#    print('a is larger')
#else:
#    print('b is larger')
#if a>c:
#    print('a is larger')
#else:
#    print('c is larger')
#if b>c:
#    print('b is larger')
#else:
#    print('c is larger')

#6
#n=int(input('enter the number:'))
#if(n%2==0):
#    print('even')
#else:
#    print('odd')

#7
#from math import sqrt
#a=int(input("Enter value of a: "))
#b=int(input("Enter value of b: "))
#c=int(input("Enter value of c: "))
#D=(b*b)-(4*a*c)
#if D >= 0:
#    x1 = (-b + sqrt(D)) / (2 * a)
#    x2 = (-b -sqrt(D)) / (2 * a)
#    print("The roots are real: {x1} and {x2}")
#else:
#    rp = -b / (2 * a)
#    ip = sqrt(-D) / (2 * a)
#print("The roots are complex: {rp} + {ip}j and {rp} - {ip}j")

#8
#num=int(input('enter number:'))
#for i in range(1,num+1):
    #if(num%i==0):
        #print(i)

#9
#num=int(input('enter number:'))
#for i in range(2,num):
  #if(num%i==0):
     #print('not prime')
     #break
#else:
   #print('prime')

#SET2
#1
#street=str(input('enter your street address:'))
#city=str(input('enter your city:'))
#state=str(input('enter your state:'))
#postalcode=(input('enter your postal code:'))
#print(street)
#print(f'{city},{state},{postalcode}')

#2
#a=int(input('enter value of a: '))
#b=int(input('enter value of b: '))
#sum=a+b
#print(f'The sum is {sum}')
#diff=a-b
#print(f'the diff is {diff}')
#product=a*b
#print(f' the product is{product}')
#quotient=a//b
#print(f' the quotient is {quotient}')
#remainder=a%b
#print(f' the remainder is {remainder}')

#3
#distance=int(input('enter distance in km : '))
#meters = distance*1000
#print(f'{meters}m')

#4
#temp=int(input('enter temp in fahrenheit: '))
#celsius= (temp - 32)*(5/9)
#print(f'The temp in celsius is {celsius} c')

#5
#measurement=int(input('enter measurement in feet: '))
#cm=measurement*30.48
#print(f'the value of 12 feet in cm is {cm} cm')

#6
#principal=int(input('enter principal amt : '))
#rate=int(input('enter interest rate: '))
#time=int(input('enter time period: ' ))
#simpleinterest=(principal*rate*time)/100
#print(f' The simple interest is {simpleinterest}')

#7
#import math
#A=int(input('enter annual amt:'))
#P=int(input('enter principal amt : '))
#r=float(input('enter interest rate: '))
#t=int(input('enter time period: ' ))
#n=int(input('no of times interst is compounded per year: '))
#calc_A=P*math.pow((1+ (r/n)),n*t)
#CI=calc_A-P
#print(calc_A,CI)

#8
#from math import pi
#r=int(input('enter value of radius:'))
#calc_Volume=(4/3)*pi*(r**3)
#print(f'the volume of sphere is {calc_Volume}')
#calc_Surfacearea=4*pi*(r**2)
#print(f'the surface area of sphere is {calc_Surfacearea}')

#9
#from math import sqrt
#a=int(input('enter value of first side:'))
#b=int(input('enter value of second side:'))
#c=int(input('enter value of third side:'))
#s=(a+b+c)/2
#print(s)
#area=sqrt(s*(s-a)*(s-b)*(s-c))
#print(f'The area of triangle is {area}')

#10
#x=5
#y=10
#x,y=y,x
#print(f'after interchanging: x={x} , y={y}')

#11
#u=int(input('enter value of initial velocity:'))
#a=int(input('enter value of acceleration:'))
#t=int(input('enter time period in s:'))
#S=(u*t)+(1/2)*a*(t**2)
#print(f'the value of displacement is {S}')

#12 to 20 same questions repeated

#21
#a=int(input('enter value of first side:'))
#b=int(input('enter value of second side:'))
#c=int(input('enter value of third side:'))
#if a==b==c:
    #print('The given triangle is equilateral')
#elif a==b!=c or a!=b==c:
    #print('The given triangle is isosceles')
#else:
    #print('The given triangle is scalene')

#22
#first_score=int(input('enter value of first score:'))
#second_score=int(input('enter value of second score:'))
#third_score=int(input('enter value of third score:'))
#avg=(first_score+second_score+third_score)/3
#print(f'The average is {avg}%')
#if avg>=75:
    #print('May proceed to next class')
#else:
    #print('Stay in this class')

#23
#hourly_rate=float(input(' enter hourly pay rate:'))
#hours_worked=float(input('enter no.of hrs worked:'))
#regular_hours=min(hours_worked,40)
#overtime_hours=max(0,hours_worked-40)
#regular_pay=regular_hours*hourly_rate
#overtime_rate=hourly_rate*1.5
#overtime_pay=overtime_rate*overtime_hours
#gross_pay=regular_pay+overtime_pay
#print(f"Hourly Pay Rate: ${hourly_rate:.2f}")
#print(f"Hours Worked: {hours_worked:.2f}")
#print(f"Regular Pay: ${regular_pay:.2f}")
#print(f"Overtime Pay: ${overtime_pay:.2f}")
#print(f"Gross Pay: ${gross_pay:.2f}")

#24
#age=int(input('enter the age :'))
#if age>=16:
    #print('They are old enough to drive')
#else:
    #years_to_wait=16-age
    #print(f'You must wait {years_to_wait} more years to drive legally')

#25
#temp=int(input('enter temperature in farenheit :'))
#if temp>=80:
    #print('Go Play Golf')
#elif temp>=70 and temp<=79:
    #print('Put on a jacket')
#else:
    #print('It is way too cold')

#26
#age=int(input('enter the age :'))
#weight=int(input('enter weight in kg :'))
#if age>18 and age<55 or weight>45:
   # print('eligible for blood donation')
#else:
   # print('not eligible for blood donation')

#27
#month=int(input('enter the month:'))
#year=int(input('enter the year:'))
#if month==2 and year%4==0 or year%100==0 and year%400==0:
    #print('No.of days is 29')
#elif month==2:
    #print('No.of days is 28')
#elif month==1 or month==3 or month==5 or month==7 or month==8 or month==10 or month==12:
    #print('No of days is 31')
#else:
    #print('No.of days is 30')

#28
#largest_num=None
#print('Enter numbers one by one. Enter o or -ve number to stop')
#while True:
    #try:
        #user_input=int(input("enter a number:"))
        #if user_input<=0:
          #  break
        #if largest_num is None:
        #    largest_num=user_input
        #elif user_input>largest_num:
           # largest_num=user_input
#    except ValueError:
#        print("Invalid input. Please enter a valid number.")
#if largest_num is not None:
#    print(f"The largest non-negative number entered was: {largest_num}")
#else:
#    print("No non-negative numbers were entered.")

#29
#def get_bmi_category(bmi):
 #   if bmi < 18.5:
  #      return "Underweight"
   # elif 18.5 <= bmi <= 24.9:
    #    return "Normal"
    #elif 25.0 <= bmi <= 29.9:
#        return "Overweight"
 #   else:
  #      return "Obese"
#def calculate_bmi(weight, height):
 #      return round((weight / (height * height)) * 703, 1)
#def main():
 #   try:
  #      num_users = int(input("Enter the number of users to calculate BMI for: "))
   # except ValueError:
    #    print("Invalid input. Please enter a valid number.")
     #   return
    #for i in range(num_users):
     #   print(f"\n--- User {i+1} ---")
      #  try:
       #     weight_lb = float(input("Enter weight in pounds: "))
        #    height_in = float(input("Enter height in inches: "))
         #   if weight_lb <= 0 or height_in <= 0:
          #      print("Error: Weight and height must be positive values.")
           #     continue
#            bmi = calculate_bmi(weight_lb, height_in)
 #           category = get_bmi_category(bmi)
  #          print(f"BMI: {bmi}")
   #         print(f"Category: {category}")
    #    except ValueError:
     #       print("Invalid input. Please enter valid numeric values for weight and height.")
#if __name__ == "__main__":
 #   main()

#30
#def find_point_location(x, y):
 #   if x == 0 and y == 0:
  #      return f"The point ({x}, {y}) is at the origin."
   # elif x == 0:
    #    return f"The point ({x}, {y}) lies on the Y-axis."
#    elif y == 0:
#        return f"The point ({x}, {y}) lies on the X-axis."
#    elif x > 0 and y > 0:
#        return f"The point ({x}, {y}) is in Quadrant I."
#    elif x < 0 and y > 0:
#        return f"The point ({x}, {y}) is in Quadrant II."
#    elif x < 0 and y < 0:
#        return f"The point ({x}, {y}) is in Quadrant III."
#    elif x > 0 and y < 0:
#        return f"The point ({x}, {y}) is in Quadrant IV."

#def main():
#    try:
#        n = int(input("Enter the number of points you want to check: "))
#        if n <= 0:
#            print("Please enter a positive number of points.")
#            return
#    except ValueError:
#        print("Invalid input. Please enter a valid number.")
#        return

#    for i in range(n):
#        print(f"\n--- Point {i+1} ---")
#        try:
#            x_coord = float(input("Enter the x-coordinate: "))
#            y_coord = float(input("Enter the y-coordinate: "))
            
#            message = find_point_location(x_coord, y_coord)
 #           print(message)
  #      except ValueError:
   #         print("Invalid input. Please enter valid numeric values for the coordinates.")

#if __name__ == "__main__":
#    main()
 
#31
#def calculate_equivalent_resistance(resistors):
#    sum_of_reciprocals = sum(1 / r for r in resistors)
#    return 1 / sum_of_reciprocals
#def calculate_total_current(voltage, equivalent_resistance):
#    return voltage / equivalent_resistance
#voltage_source = 110.0
#resistors = [15.4, 21.9, 11.7]  
#equivalent_resistance = calculate_equivalent_resistance(resistors)
#total_current = calculate_total_current(voltage_source, equivalent_resistance)
#print(f"The equivalent resistance of the circuit is: {equivalent_resistance:.2f} Ω")
#print(f"The total current in the circuit is: {total_current:.2f} A")

#32
#import math
#def display_trigonometry_table(init_degree, final_degree, step_degree):
#    print(f"{'Angle (deg)':<15} {'Sine':<15} {'Cosine':<15}")
#    print("-" * 45) 
#    for degree in range(init_degree, final_degree + step_degree, step_degree):
#        radian = math.radians(degree)
#        sine_value = math.sin(radian)
#        cosine_value = math.cos(radian)
#        print(f"{degree:<15} {sine_value:<15.4f} {cosine_value:<15.4f}")
#init_degree = 0
#final_degree = 90
#step_degree = 15
#display_trigonometry_table(init_degree, final_degree, step_degree)

#33
#CM_TO_INCH_FACTOR = 0.3937
#def display_conversion_table(start_cm, end_cm):
#    print(f"{'Centimeters':<15} {'Inches':<15}")
#    print("-" * 30)
#    for cm in range(start_cm, end_cm + 10, 10):
#        inches = cm * CM_TO_INCH_FACTOR
#        print(f"{cm:<15} {inches:<15.2f}")
#def main():
#    try:
#        smallest_cm = int(input("Enter the smallest number of centimeters: "))
#        largest_cm = int(input("Enter the largest number of centimeters: "))
#        if smallest_cm < 0 or largest_cm < 0:
#            print("Please enter non-negative values for centimeters.")
#            return
#        if smallest_cm > largest_cm:
#            print("The smallest value cannot be greater than the largest value.")
#            return
#        display_conversion_table(smallest_cm, largest_cm)
#    except ValueError:
#            print("Invalid input. Please enter valid whole numbers.")
#if __name__ == "__main__":
#    main()

#34
#temperatures = [55, 62, 68, 74, 59, 45, 41, 58, 60, 67, 65, 78, 82, 88, 91, 92, 0, 93, 87, 80, 78, 79, 72, 68, 61, 59]
#hot_days = 0
#pleasant_days = 0
#cold_days = 0
#total_temperature = 0
#print("Temperature Analysis:")
#for temp in temperatures:
#    total_temperature += temp
    
#    if temp >= 85:
#        category = "Hot"
#        hot_days += 1
#     elif 60 <= temp <= 84:
#        category = "Pleasant"
#        pleasant_days += 1
#    else:  
#        category = "Cold"
#        cold_days += 1
        
#    print(f"Temperature: {temp}° -> Category: {category}")
#print("\n--- Summary ---")
#print(f"Number of hot days: {hot_days}")
#print(f"Number of pleasant days: {pleasant_days}")
#print(f"Number of cold days: {cold_days}")
#num_days = len(temperatures)
#if num_days > 0:
#    average_temperature = total_temperature / num_days
#    print(f"Average temperature: {average_temperature:.2f}°")
#else:
#    print("No temperature data available to calculate the average.")

#35
#a)
#def get_beaufort_description(speed):
#    if speed < 1:
#        return "Calm"
#    elif 1 <= speed <= 3:
#        return "Light air"
#    elif 4 <= speed <= 27:
#        return "Breeze"
#    elif 28 <= speed <= 47:
#        return "Gale"
#    elif 48 <= speed <= 63:
#        return "Storm"
#    else: 
#        return "Hurricane"
#try:
#    wind_speed = float(input("Enter the wind speed in knots: "))
#    description = get_beaufort_description(wind_speed)
#    print(f"The wind speed of {wind_speed} knots corresponds to: {description}")
#except ValueError:
#    print("Invalid input. Please enter a numerical value for wind speed.")

#b)
#def get_beaufort_description(speed):
#    if speed < 1:
#        return "Calm"
#    elif 1 <= speed <= 3:
#        return "Light air"
#    elif 4 <= speed <= 27:
#        return "Breeze"
#    elif 28 <= speed <= 47:
#        return "Gale"
#    elif 48 <= speed <= 63:
#        return "Storm"
#    else:  
#        return "Hurricane"
#try:
#     num_cities = int(input("Enter the number of cities (n): "))
#     if num_cities <= 0:
#         print("Number of cities must be a positive integer.")
#    else:
#        for i in range(num_cities):
#            print(f"\n--- City {i+1} ---")
#            description = get_beaufort_description(wind_speed)
 #           print(f"The wind speed of {wind_speed} knots corresponds to: {description}")
#
#except ValueError:
#    print("Invalid input. Please ensure 'n' is an integer and wind speeds are numerical values.")

#36
#def calculate_total_retail_value():
#    prices ={ 1: 2.98,
#              2: 4.50,
#              3: 9.98,
#              4: 4.49,
#              5: 6.87}
#    total_retail_value = 0.0
#    print("Enter product sales data. Enter '0' for product number to stop.")
#    while True:
#        try:
#            product_number_str = input("Enter product number (1-5, or 0 to exit): ")
#            product_number = int(product_number_str)
#            if product_number == 0:
#                break 
#            if product_number not in prices:
#                print("Invalid product number. Please enter a number between 1 and 5.")
#                continue
#            quantity_sold_str = input(f"Enter quantity sold for product {product_number}: ")
#            quantity_sold = int(quantity_sold_str)
#            if quantity_sold < 0:
#                print("Quantity sold cannot be negative. Please enter a positive number.")
#                continue
#            retail_price = prices[product_number]
#            transaction_value = retail_price * quantity_sold
#            total_retail_value += transaction_value
#        except ValueError:
#            print("Invalid input. Please enter a valid number for product number and quantity.")
#        except Exception as e:
#            print(f"An unexpected error occurred: {e}")
#    print(f"\nTotal retail value of all products sold last week: ${total_retail_value:.2f}")
#calculate_total_retail_value()

#37
#flights = [
#    {"departure_str": "8:00 a.m.", "arrival_str": "10:16 a.m.", "departure_minutes": 480, "arrival_minutes": 616},
#    {"departure_str": "9:43 a.m.", "arrival_str": "11:52 a.m.", "departure_minutes": 583, "arrival_minutes": 712},
#    {"departure_str": "11:19 a.m.", "arrival_str": "1:31 p.m.", "departure_minutes": 679, "arrival_minutes": 811},
#    {"departure_str": "12:47 p.m.", "arrival_str": "3:00 p.m.", "departure_minutes": 767, "arrival_minutes": 900},
#    {"departure_str": "2:00 p.m.", "arrival_str": "4:08 p.m.", "departure_minutes": 840, "arrival_minutes": 968},
#    {"departure_str": "3:45 p.m.", "arrival_str": "5:55 p.m.", "departure_minutes": 945, "arrival_minutes": 1075},
#    {"departure_str": "7:00 p.m.", "arrival_str": "9:20 p.m.", "departure_minutes": 1140, "arrival_minutes": 1340},
#    {"departure_str": "9:45 p.m.", "arrival_str": "11:58 p.m.", "departure_minutes": 1305, "arrival_minutes": 1438},
#]
#def convert_to_minutes_since_midnight(time_str_24hr):
#    try:
#        hours, minutes = map(int, time_str_24hr.split(':'))
#        return hours * 60 + minutes
#    except ValueError:
#        print("Invalid time format. Please use HH:MM.")
#        return -1
#user_time_input = input("Enter a 24-hour time (HH:MM): ")
#user_minutes = convert_to_minutes_since_midnight(user_time_input)
#if user_minutes == -1:
#    exit()
#min_diff = float('inf')
#closest_flight = None
#for flight in flights:
#    diff = abs(user_minutes - flight["departure_minutes"])
#    if diff < min_diff:
#        min_diff = diff
#        closest_flight = flight
#if closest_flight:
#    print(f"Closest departure time is {closest_flight['departure_str']}, arriving at {closest_flight['arrival_str']}.")
#else:
#    print("No flights found in the schedule.")

#38
#def calculate_tax(income):
#    tax = 0.0
#    if income <= 750:
#        tax = 0.01 * income
#    elif income <= 2250:
#        tax = 7.50 + 0.02 * (income - 750)
#    elif income <= 3750:
#        tax = 37.50 + 0.03 * (income - 2250)
#    elif income <= 5250:
#        tax = 82.50 + 0.04 * (income - 3750)
#    elif income <= 7000:
#        tax = 142.50 + 0.05 * (income - 5250)
#    else: 
#        tax = 230.00 + 0.06 * (income - 7000)
#    return tax
#try:
#    taxable_income = float(input("Enter the amount of taxable income: $"))
#    if taxable_income < 0:
#        print("Taxable income cannot be negative.")
#    else:
#        tax_due = calculate_tax(taxable_income)
#        print(f"The tax due is: ${tax_due:.2f}")
#except ValueError:
#    print("Invalid input. Please enter a numerical value for income.")
#try:
#    num_cities = int(input("Enter the number of cities to calculate tax for: "))
#    if num_cities <= 0:
#        print("Number of cities must be a positive integer.")
#    else:
#        for i in range(num_cities):
#            print(f"\n--- City {i+1} ---")
#            taxable_income_city = float(input("Enter the amount of taxable income for this resident: $"))
#            if taxable_income_city < 0:
#                print("Taxable income cannot be negative.")
#            else:
#                tax_due_city = calculate_tax(taxable_income_city)
#                print(f"The tax due for City {i+1} resident is: ${tax_due_city:.2f}")

#except ValueError:
#    print("Invalid input. Please enter a valid number.")

#39
#def calculate_new_credit_limit(old_limit):
#    return old_limit / 2
#print("--- Customer Credit Status Analysis ---")
#for i in range(3): 
#    print(f"\n--- Customer {i+1} ---")
#    try:
#        account_number = input("Enter customer's account number: ")
#        old_credit_limit = float(input("Enter credit limit before recession: $"))
#        current_balance = float(input("Enter current balance: $"))
#        if old_credit_limit < 0 or current_balance < 0:
#            print("Credit limit and current balance cannot be negative. Please enter valid amounts.")
#            continue 

#        new_credit_limit = calculate_new_credit_limit(old_credit_limit)

#        print(f"Customer {account_number} - New Credit Limit: ${new_credit_limit:.2f}")

#        if current_balance > new_credit_limit:
#            print(f"Alert: Customer {account_number}'s current balance (${current_balance:.2f}) exceeds the new credit limit (${new_credit_limit:.2f}).")
#        else:
#            print(f"Customer {account_number}'s current balance (${current_balance:.2f}) is within the new credit limit (${new_credit_limit:.2f}).")
#    except ValueError:
#        print("Invalid input. Please enter numerical values for credit limit and balance.")
#    except Exception as e:
#        print(f"An unexpected error occurred: {e}")







        
        


















   
