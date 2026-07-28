# length, time, speed, weight, area, volume, temperature
import time
def delayed_print(text):
    print(text)
time.sleep(1)
delayed_print("Hello! Welcome to unit converter!")

def delayed_print(text):
    print(text)
time.sleep(3)
delayed_print("ATTENTION!! This converter only works for length, time, speed, weight, and temperature units ONLY.")

def delayed_print(text):
    print(text)
time.sleep(4)
delayed_print("You will be asked to enter a number which is designated to each unit. Please note, length(1), time(2), speed(3), weight(4), and temperature(5).")

time.sleep(5)
unit = int(input("Please enter the designated number which matches the unit you want to convert: "))
if unit == 1:
    time.sleep(2)
    delayed_print("You have selected the LENGTH unit.")

    time.sleep(2)
    a = int(input("Enter the number which corresponds to the unit you want to convert, mm(1), cm(2), m(3), dm(4), km(5), miles(6): "))

    time.sleep(3)
    b = int(input("Enter the number which corresponds to the unit you want to convert it to, mm(1), cm(2), m(3), dm(4), km(5), miles(6): "))
    if a == 1 and b == 1:
        print("You have selected the same units. Please enter different units.")

    elif a == 1 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in millimeters: "))
        time.sleep(3)
        second = first/10
        print("The amount when converted into centimeters, is ",second,"cm.")

    elif a == 1 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in millimeters: "))
        time.sleep(3)
        second = first / 1000
        print("The amount when converted into meters, is ", second, "m.")

    elif a == 1 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in millimeters: "))
        time.sleep(3)
        second = first / 100
        print("The amount when converted into decimeters, is ", second, "dm.")

    elif a == 1 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in millimeters: "))
        time.sleep(3)
        second = first / 1000000
        print("The amount when converted into kilometers, is ", second, "km.")

    elif a == 1 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in millimeters: "))
        time.sleep(3)
        second = first / 1609344
        print("The amount when converted into miles, is ", second, "miles.")

    elif a == 2 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in centimeters: "))
        time.sleep(3)
        second = first * 10
        print("The amount when converted into millimeters, is ", second, "mm.")

    elif a == 2 and b == 2:
        print("You have entered the same units. Please enter different units.")

    elif a == 2 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in centimeters: "))
        time.sleep(3)
        second = first / 100
        print("The amount when converted into meters, is ", second, "m.")

    elif a == 2 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in centimeters: "))
        time.sleep(3)
        second = first / 10
        print("The amount when converted into decimeters, is ", second, "dm.")

    elif a == 2 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in centimeters: "))
        time.sleep(3)
        second = first / 100000
        print("The amount when converted into kilometers, is ", second, "km.")

    elif a == 2 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in centimeters: "))
        time.sleep(3)
        second = first / 160934.4
        print("The amount when converted into miles, is ", second, "miles.")

    elif a == 3 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in meters: "))
        time.sleep(3)
        second = first * 1000
        print("The amount when converted into millimeters, is ", second, "mm.")

    elif a == 3 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in meters: "))
        time.sleep(3)
        second = first * 100
        print("The amount when converted into centimeters, is ", second, "cm.")

    elif a == 3 and b == 3:
        print("You have entered the same units. Please enter different units.")

    elif a == 3 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in meters: "))
        time.sleep(3)
        second = first * 10
        print("The amount when converted into decimeters, is ", second, "dm.")

    elif a == 3 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in meters: "))
        time.sleep(3)
        second = first / 1000
        print("The amount when converted into kilometers, is ", second, "km.")

    elif a == 3 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in centimeters: "))
        time.sleep(3)
        second = first / 1609.344
        print("The amount when converted into miles, is ", second, "miles.")

    elif a == 4 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in decimeters: "))
        time.sleep(3)
        second = first * 100
        print("The amount when converted into millimeters, is ", second, "mm.")

    elif a == 4 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in decimeters: "))
        time.sleep(3)
        second = first * 10
        print("The amount when converted into centimeters, is ", second, "cm.")

    elif a == 4 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in decimeters: "))
        time.sleep(3)
        second = first / 10
        print("The amount when converted into meters, is ", second, "m.")

    elif a == 4 and b == 4:
      print("You have entered the same units. Please enter different units.")

    elif a == 4 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in decimeters: "))
        time.sleep(3)
        second = first / 10000
        print("The amount when converted into kilometers, is ", second, "km.")

    elif a == 4 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in centimeters: "))
        time.sleep(3)
        second = first / 16093.44
        print("The amount when converted into miles, is ", second, "miles.")

    elif a == 5 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilometers: "))
        time.sleep(3)
        second = first * 1000000
        print("The amount when converted into millimeters, is ", second, "mm.")

    elif a == 5 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilometers: "))
        time.sleep(3)
        second = first * 100000
        print("The amount when converted into centimeters, is ", second, "cm.")

    elif a == 5 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilometers: "))
        time.sleep(3)
        second = first * 1000
        print("The amount when converted into meters, is ", second, "m.")

    elif a == 5 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilometers: "))
        time.sleep(3)
        second = first * 10000
        print("The amount when converted into decimeters, is ", second, "dm.")

    elif a == 5 and b == 5:
        print("You have entered the same units. Please enter different units.")

    elif a == 5 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilometers: "))
        time.sleep(3)
        second = first / 1.609344
        print("The amount when converted into miles, is ", second, "miles.")

    elif a == 6 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in miles: "))
        time.sleep(3)
        second = first * 1609344
        print("The amount when converted into millimeters, is ", second, "mm.")

    elif a == 6 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in miles: "))
        time.sleep(3)
        second = first * 160934.4
        print("The amount when converted into centimeters, is ", second, "cm.")

    elif a == 6 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in miles: "))
        time.sleep(3)
        second = first * 1609.344
        print("The amount when converted into meters, is ", second, "m.")

    elif a == 6 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in miles: "))
        time.sleep(3)
        second = first * 16093.44
        print("The amount when converted into decimeters, is ", second, "dm.")

    elif a == 6 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in miles: "))
        time.sleep(3)
        second = first * 1.609344
        print("The amount when converted into kilometer, is ", second, "km.")

    elif a == 6 and b == 6:
       print("You have entered the same units. Please enter different units.")

    else:
        print("Please enter a valid number! ")

elif unit == 2:
    time.sleep(2)
    delayed_print("You have selected the TIME unit.")

    time.sleep(2)
    a = int(input("Enter the number which corresponds to the unit you want to convert, ms(1), s(2), min(3), hour(4), day(5), week(6), month(7), year(8): "))

    time.sleep(3)
    b = int(input("Enter the number which corresponds to the unit you want to convert it to, ms(1), s(2), min(3), hour(4), day(5), week(6), month(7), year(8): "))

    if a == 1 and b == 1:
        print("You have entered the same units. Please enter different units.")

    elif a == 1 and b == 2:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in milliseconds: "))
        second = first / 1000
        print("The amount when converted into seconds, is ", second, "s.")

    elif a == 1 and b == 3:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in milliseconds: "))
        second = first / 60000
        print("The amount when converted into minutes, is ", second, "min.")

    elif a == 1 and b == 4:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in milliseconds: "))
        second = first / 3600000
        print("The amount when converted into hours, is ", second, "h.")

    elif a == 1 and b == 5:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in milliseconds: "))
        second = first / 86400000
        print ("The amount when converted into days, is ", second, "d.")

    elif a == 1 and b == 6:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in milliseconds: "))
        second = first / 604800000
        print("The amount when converted into weeks, is ", second, "weeks.")

    elif a == 1 and b == 7:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in milliseconds: "))
        second = first / 2419200000
        print("The amount when converted into months, is", second, "months.")

    elif a == 1 and b == 8:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in milliseconds: "))
        second = first / 29030400000
        print("The amount when converted into years, is ", second, "years.")

    elif a == 2 and b == 1:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in seconds: "))
        second = first * 1000
        print("The amount when converted into milliseconds, is ", second, "ms.")

    elif a == 2 and b == 2:
        print("You have entered the same units. Please enter different units.")

    elif a == 2 and b == 3:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in seconds: "))
        second = first / 60
        print("The amount when converted into minutes, is ", second, "min.")

    elif a == 2 and b == 4:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in seconds: "))
        second = first / 3600
        print("The amount when converted into hours, is ", second, "h.")

    elif a == 2 and b == 5:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in seconds: "))
        second = first / 86400
        print ("The amount when converted into days, is ", second, "d.")

    elif a == 2 and b == 6:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in seconds: "))
        second = first / 604800
        print("The amount when converted into weeks, is ", second, "weeks.")

    elif a == 2 and b == 7:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in seconds: "))
        second = first / 2419200
        print("The amount when converted into months, is", second, "months.")

    elif a == 2 and b == 8:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in seconds: "))
        second = first / 29030400
        print("The amount when converted into years, is ", second, "years.")

    elif a == 3 and b == 1:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in minutes: "))
        second = first * 60000
        print("The amount when converted into milliseconds, is ", second, "ms.")

    elif a == 3 and b == 2:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in minutes: "))
        second = first * 60
        print("The amount when converted into seconds, is ", second, "s.")

    elif a == 3 and b == 3:
        print("You have entered the same units. Please enter different units.")

    elif a == 3 and b == 4:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in minutes: "))
        second = first / 60
        print("The amount when converted into hours, is ", second, "h.")

    elif a == 3 and b == 5:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in minutes: "))
        second = first / 1440
        print ("The amount when converted into days, is ", second, "d.")

    elif a == 3 and b == 6:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in minutes: "))
        second = first / 10080
        print("The amount when converted into weeks, is ", second, "weeks.")

    elif a == 3 and b == 7:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in minutes: "))
        second = first / 40320
        print("The amount when converted into months, is", second, "months.")

    elif a == 3 and b == 8:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in minutes: "))
        second = first / 483840
        print("The amount when converted into years, is ", second, "years.")

    elif a == 4 and b == 1:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in hours: "))
        second = first * 3600000
        print("The amount when converted into milliseconds, is ", second, "ms.")

    elif a == 4 and b == 2:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in hours: "))
        second = first * 3600
        print("The amount when converted into seconds, is ", second, "s.")

    elif a == 4 and b == 3:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in hours: "))
        second = first / 60
        print("The amount when converted into minutes, is ", second, "min.")

    elif a == 4 and b == 4:
        print("You have entered the same units. Please enter different units.")

    elif a == 4 and b == 5:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in hours: "))
        second = first / 24
        print ("The amount when converted into days, is ", second, "d.")

    elif a == 4 and b == 6:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in hours: "))
        second = first / 168
        print("The amount when converted into weeks, is ", second, "weeks.")

    elif a == 4 and b == 7:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in hours: "))
        second = first / 672
        print("The amount when converted into months, is", second, "months.")

    elif a == 4 and b == 8:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in hours: "))
        second = first / 8064
        print("The amount when converted into years, is ", second, "years.")
#changes need to be made from here ***
    elif a == 5 and b == 1:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in days: "))
        second = first * 86400000
        print("The amount when converted into milliseconds, is ", second, "ms.")

    elif a == 5 and b == 2:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in days: "))
        second = first * 86400
        print("The amount when converted into seconds, is ", second, "s.")

    elif a == 5 and b == 3:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in days: "))
        second = first * 1440
        print("The amount when converted into minutes, is ", second, "min.")

    elif a == 5 and b == 4:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in days: "))
        second = first * 24
        print("The amount when converted into hours, is ", second, "hours.")

    elif a == 5 and b == 5:
        print("You have entered the same units. Please enter different units.")

    elif a == 5 and b == 6:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in days: "))
        second = first / 7
        print("The amount when converted into weeks, is ", second, "weeks.")

    elif a == 5 and b == 7:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in days: "))
        second = first / 31
        print("The amount when converted into months, is", second, "months.")

    elif a == 5 and b == 8:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in days: "))
        second = first / 365
        print("The amount when converted into years, is ", second, "years.")
#changes>
    elif a == 6 and b == 1:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in weeks: "))
        second = first * 604800000
        print("The amount when converted into milliseconds, is ", second, "ms.")

    elif a == 6 and b == 2:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in weeks: "))
        second = first * 604800
        print("The amount when converted into seconds, is ", second, "s.")

    elif a == 6 and b == 3:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in weeks: "))
        second = first * 10080
        print("The amount when converted into minutes, is ", second, "min.")

    elif a == 6 and b == 4:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in weeks: "))
        second = first * 168
        print("The amount when converted into hours, is ", second, "hours.")

    elif a == 6 and b == 5:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in weeks: "))
        second = first * 7
        print("The amount when converted into weeks, is ", second, "weeks.")

    elif a == 6 and b == 6:
        print("You have entered the same units. Please enter different units.")

    elif a == 6 and b == 7:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in weeks: "))
        second = first / 4.348125
        print("The amount when converted into months, is", second, "months.")

    elif a == 6 and b == 8:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in weeks: "))
        second = first / 52.142857
        print("The amount when converted into years, is ", second, "years.")

    elif a == 7 and b == 1:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in months: "))
        second = first * 2629746000
        print("The amount when converted into milliseconds, is ", second, "ms.")

    elif a == 7 and b == 2:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in months: "))
        second = first * 2629746
        print("The amount when converted into seconds, is ", second, "s.")

    elif a == 7 and b == 3:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in months: "))
        second = first * 43829.1
        print("The amount when converted into minutes, is ", second, "min.")

    elif a == 7 and b == 4:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in months: "))
        second = first * 730.485
        print("The amount when converted into hours, is ", second, "hours.")

    elif a == 7 and b == 5:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in months: "))
        second = first / 31
        print("The amount when converted into days, is", second, "days.")

    elif a == 7 and b == 6:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in months: "))
        second = first * 4.34
        print("The amount when converted into weeks, is ", second, "weeks.")

    elif a == 7 and b == 7:
        print("You have entered the same units. Please enter different units.")


    elif a == 7 and b == 8:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in months: "))
        second = first / 12
        print("The amount when converted into years, is ", second, "years.")

    elif a == 8 and b == 1:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in years: "))
        second = first * 31556952000
        print("The amount when converted into milliseconds, is ", second, "ms.")

    elif a == 8 and b == 2:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in years: "))
        second = first * 31556952
        print("The amount when converted into seconds, is ", second, "s.")

    elif a == 8 and b == 3:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in years: "))
        second = first * 525,949.2
        print("The amount when converted into minutes, is ", second, "min.")

    elif a == 8 and b == 4:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in years: "))
        second = first * 8,765.82
        print("The amount when converted into hours, is ", second, "hours.")

    elif a == 8 and b == 5:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in months: "))
        second = first * 365.2425
        print("The amount when converted into days, is", second, "days.")

    elif a == 8 and b == 6:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in years: "))
        second = first * 52.1775
        print("The amount when converted into weeks, is ", second, "weeks.")

    elif a == 8 and b == 7:
        first = int(input("Please enter the amount of time you want to convert, mind you this is in years: "))
        second = first * 122
        print("The amount when converted into months, is", second, "months.")

    elif a == 8 and b == 8:
        print("You have entered the same units. Please enter different units.")

    else:
        print("Please enter a valid number! ")


elif unit == 3:
    time.sleep(2)
    delayed_print("You have selected the SPEED unit.")

    time.sleep(2)
    a = int(input("Enter the number which corresponds to the unit you want to convert, mm/s(1), cm/s(2), m/s(3), km/h(4), mph(5): "))

    time.sleep(3)
    b = int(input("Enter the number which corresponds to the unit you want to convert it to, mm/s(1), cm/s(2), m/s(3), km/h(4), mph(5): "))

    if a == 1 and b == 1:
        print("You have selected the same units. Please enter different units.")

    elif a == 1 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in mm/s: "))
        time.sleep(3)
        second = first/10
        print("The amount when converted into cm/s, is ",second,"cm/s.")

    elif a == 1 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in mm/s: "))
        time.sleep(3)
        second = first / 1000
        print("The amount when converted into m/s, is ", second, "m/s.")

    elif a == 1 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in mm/s: "))
        time.sleep(3)
        second = first * 0.0036
        print("The amount when converted into km/h, is ", second, "km/h.")

    elif a == 1 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in mm/s: "))
        time.sleep(3)
        second = first * 0.002236936
        print("The amount when converted into mph, is ", second, "mph.")

    elif a == 2 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in cm/s: "))
        time.sleep(3)
        second = first * 10
        print("The amount when converted into mm/s, is ", second, "mm/s.")

    elif a == 2 and b == 2:
        print("You have entered the same units. Please enter different units.")

    elif a == 2 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in cm/s: "))
        time.sleep(3)
        second = first / 100
        print("The amount when converted into m/s, is ", second, "m/s.")

    elif a == 2 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in cm/s: "))
        time.sleep(3)
        second = first * 0.036
        print("The amount when converted into km/h, is ", second, "km/h.")

    elif a == 2 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in cm/s: "))
        time.sleep(3)
        second = first * 0.0223694
        print("The amount when converted into mph, is ", second, "mph.")

    elif a == 3 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in m/s: "))
        time.sleep(3)
        second = first * 1000
        print("The amount when converted into mm/s, is ", second, "mm/s.")

    elif a == 3 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in m/s: "))
        time.sleep(3)
        second = first * 100
        print("The amount when converted into cm/s, is ", second, "cm/s.")

    elif a == 3 and b == 3:
        print("You have entered the same units. Please enter different units.")

    elif a == 3 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in m/s: "))
        time.sleep(3)
        second = first * 3.6
        print("The amount when converted into km/h, is ", second, "km/h.")

    elif a == 3 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in m/s: "))
        time.sleep(3)
        second = first * 2.236936
        print("The amount when converted into mph, is ", second, "mph.")

    elif a == 4 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in km/h: "))
        time.sleep(3)
        second = first * 277.77
        print("The amount when converted into mm/s, is ", second, "mm/s.")

    elif a == 4 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in km/h: "))
        time.sleep(3)
        second = first * 27.777
        print("The amount when converted into cm/s, is ", second, "cm/s.")

    elif a == 4 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in km/h: "))
        time.sleep(3)
        second = first / 3.6
        print("The amount when converted into m/s, is ", second, "m/s.")

    elif a == 4 and b == 4:
      print("You have entered the same units. Please enter different units.")

    elif a == 4 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in km/h: "))
        time.sleep(3)
        second = first * 0.621371
        print("The amount when converted into mph, is ", second, "mph.")

    elif a == 5 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in mph: "))
        time.sleep(3)
        second = first * 447.04
        print("The amount when converted into mm/s, is ", second, "mm/s.")

    elif a == 5 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in mph: "))
        time.sleep(3)
        second = first * 44.704
        print("The amount when converted into cm/s, is ", second, "cm/s.")

    elif a == 5 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in mph: "))
        time.sleep(3)
        second = first * 0.44704
        print("The amount when converted into m/s, is ", second, "m/s.")

    elif a == 5 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in mph: "))
        time.sleep(3)
        second = first * 1.609344
        print("The amount when converted into km/h, is ", second, "km/h.")

    elif a == 5 and b == 5:
        print("You have entered the same units. Please enter different units.")

    else:
        print("Please enter a valid unit")


elif unit == 4:
    time.sleep(2)
    delayed_print("You have selected the WEIGHT unit.")

    time.sleep(2)
    a = int(input(
        "Enter the number which corresponds to the unit you want to convert, mg(1), g(2), kg(3), ton(4), oz(5), lb(6): "))

    time.sleep(3)
    b = int(input(
        "Enter the number which corresponds to the unit you want to convert it to, mg(1), g(2), kg(3), ton(4), oz(5), lb(6): "))
    if a == 1 and b == 1:
        print("You have selected the same units. Please enter different units.")

    elif a == 1 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in milligram: "))
        time.sleep(3)
        second = first / 1000
        print("The amount when converted into gram, is ", second, "g.")

    elif a == 1 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in milligram: "))
        time.sleep(3)
        second = first / 1000000
        print("The amount when converted into kilogram, is ", second, "kg.")

    elif a == 1 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in milligram: "))
        time.sleep(3)
        second = first / 1000000000
        print("The amount when converted into ton, is ", second, "T.")

    elif a == 1 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in milligram: "))
        time.sleep(3)
        second = first * 0.000035274
        print("The amount when converted into ounces, is ", second, "oz.")

    elif a == 1 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in milligram: "))
        time.sleep(3)
        second = first * 0.00000220462
        print("The amount when converted into pounds, is ", second, "lbs.")

    elif a == 2 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in grams: "))
        time.sleep(3)
        second = first * 1000
        print("The amount when converted into milligram, is ", second, "mg.")

    elif a == 2 and b == 2:
        print("You have entered the same units. Please enter different units.")

    elif a == 2 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in grams: "))
        time.sleep(3)
        second = first / 1000
        print("The amount when converted into kilogram, is ", second, "kg.")

    elif a == 2 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in grams: "))
        time.sleep(3)
        second = first / 1000000
        print("The amount when converted into tons, is ", second, "T.")

    elif a == 2 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in grams: "))
        time.sleep(3)
        second = first * 0.035273962
        print("The amount when converted into ounces, is ", second, "oz.")

    elif a == 2 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in grams: "))
        time.sleep(3)
        second = first * 0.002204623
        print("The amount when converted into pounds, is ", second, "lbs.")

    elif a == 3 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilograms: "))
        time.sleep(3)
        second = first * 1000000
        print("The amount when converted into milligrams, is ", second, "mg.")

    elif a == 3 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilograms: "))
        time.sleep(3)
        second = first * 1000
        print("The amount when converted into grams, is ", second, "g.")

    elif a == 3 and b == 3:
        print("You have entered the same units. Please enter different units.")

    elif a == 3 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilograms: "))
        time.sleep(3)
        second = first / 1000
        print("The amount when converted into tons, is ", second, "T.")

    elif a == 3 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilograms: "))
        time.sleep(3)
        second = first * 35.273962
        print("The amount when converted into ounces, is ", second, "oz.")

    elif a == 3 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in kilograms: "))
        time.sleep(3)
        second = first * 2.204623
        print("The amount when converted into pounds, is ", second, "lbs.")

    elif a == 4 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in tons: "))
        time.sleep(3)
        second = first * 1000000000
        print("The amount when converted into milligrams, is ", second, "mg.")

    elif a == 4 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in tons: "))
        time.sleep(3)
        second = first * 1000000
        print("The amount when converted into grams, is ", second, "g.")

    elif a == 4 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in tons: "))
        time.sleep(3)
        second = first * 1000
        print("The amount when converted into kilograms, is ", second, "kgs.")

    elif a == 4 and b == 4:
        print("You have entered the same units. Please enter different units.")

    elif a == 4 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in tons: "))
        time.sleep(3)
        second = first * 35273.962
        print("The amount when converted into ounces, is ", second, "oz.")

    elif a == 4 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in tons: "))
        time.sleep(3)
        second = first * 2204.623
        print("The amount when converted into pounds, is ", second, "lbs.")

    elif a == 5 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in ounces: "))
        time.sleep(3)
        second = first * 28349.523125
        print("The amount when converted into milligrams, is ", second, "mg.")

    elif a == 5 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in ounces: "))
        time.sleep(3)
        second = first * 28.349523125
        print("The amount when converted into grams, is ", second, "g.")

    elif a == 5 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in ounces: "))
        time.sleep(3)
        second = first * 0.028349523125
        print("The amount when converted into kilograms, is ", second, "kgs.")

    elif a == 5 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in ounces: "))
        time.sleep(3)
        second = first * 0.000028349523125
        print("The amount when converted into tons, is ", second, "T.")

    elif a == 5 and b == 5:
        print("You have entered the same units. Please enter different units.")

    elif a == 5 and b == 6:
        first = int(input("Please enter the amount you want to convert, mind you this is in ounces: "))
        time.sleep(3)
        second = first / 16
        print("The amount when converted into pounds, is ", second, "lbs.")

    elif a == 6 and b == 1:
        first = int(input("Please enter the amount you want to convert, mind you this is in pounds: "))
        time.sleep(3)
        second = first * 453592.37
        print("The amount when converted into milligrams, is ", second, "mg.")

    elif a == 6 and b == 2:
        first = int(input("Please enter the amount you want to convert, mind you this is in pounds: "))
        time.sleep(3)
        second = first * 453.59237
        print("The amount when converted into grams, is ", second, "g.")

    elif a == 6 and b == 3:
        first = int(input("Please enter the amount you want to convert, mind you this is in pounds: "))
        time.sleep(3)
        second = first * 0.45359237
        print("The amount when converted into kilograms, is ", second, "kgs.")

    elif a == 6 and b == 4:
        first = int(input("Please enter the amount you want to convert, mind you this is in pounds: "))
        time.sleep(3)
        second = first * 0.00045359237
        print("The amount when converted into tons, is ", second, "T.")

    elif a == 6 and b == 5:
        first = int(input("Please enter the amount you want to convert, mind you this is in pounds: "))
        time.sleep(3)
        second = first * 16
        print("The amount when converted into ounces, is ", second, "oz.")

    elif a == 6 and b == 6:
        print("You have entered the same units. Please enter different units.")

    else:
        print("Please enter a valid number! ")

elif unit == 5:
    time.sleep(2)
    delayed_print("You have selected the TEMPERATURE unit.")

    time.sleep(2)
    a = int(input(
        "Enter the number which corresponds to the unit you want to convert, celsius(1), fahrenheit(2), and kelvin(3): "))

    time.sleep(3)
    b = int(input(
        "Enter the number which corresponds to the unit you want to convert it to, celsius(1), fahrenheit(2), and kelvin(3): "))
    if a == 1 and b == 1:
        print("You have selected the same units. Please enter different units.")

    elif a == 1 and b == 2:
        first = int(input("Please enter the temperature you want to convert, mind you this is in celsius: "))
        time.sleep(3)
        second = (first * 9/5) + 32
        print("The amount when converted into faherenheit, is ", second, "F.")

    elif a == 1 and b == 3:
        first = int(input("Please enter the temperature you want to convert, mind you this is in celsius: "))
        time.sleep(3)
        second = first + 273.15
        print("The amount when converted into kelvin, is ", second, "K.")

    elif a == 2 and b == 1:
        first = int(input("Please enter the temperature you want to convert, mind you this is in fahrenheit: "))
        time.sleep(3)
        second = (first - 32) * 5/9
        print("The amount when converted into celsius, is ", second, "C.")

    elif a == 2 and b == 2:
        print("You have entered the same units. Please enter different units.")

    elif a == 2 and b == 3:
        first = int(input("Please enter the temperature you want to convert, mind you this is in fahrenheit: "))
        time.sleep(3)
        second = ((first - 32) * 5/9) + 273.15
        print("The amount when converted into kelvin, is ", second, "K.")

    elif a == 3 and b == 1:
        first = int(input("Please enter the temperature you want to convert, mind you this is in kelvin: "))
        time.sleep(3)
        second = first - 273.15
        print("The amount when converted into celsius, is ", second, "C.")

    elif a == 3 and b == 2:
        first = int(input("Please enter the temperature you want to convert, mind you this is in kelvin: "))
        time.sleep(3)
        second = ((first - 273.15) * 9/5) + 32
        print("The amount when converted into fahrenheit, is ", second, "F.")

    elif a == 3 and b == 3:
        print("You have entered the same units. Please enter different units.")

else:
    print("Please enter a valid unit")

time.sleep(2)
print("Thank you for using Unit Converter!!")

# Giving ready-made options instead of many options is better.