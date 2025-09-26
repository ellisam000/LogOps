# a = 18
# b = 16
#
# # ==, !=, >, <, <=,
#
# # take 2 things and returns True or False
#
# print(a > b)
#
# # Logical Operators
# # Not Operator [not] : Reverses the boolean value. So True becomes False
# # and False becomes True.
#
# is_raining = bool(input(" Is it raining?: LEave blank for False. Type anything for True. "))
#
# is_not_raining = not is_raining
#
# print(f"Is it not raining?: {is_not_raining}")
#
# # And Operator [and] : Operate on 2 boolean values. Only True if both values are True.
# # otherwise False.
#
# # And Operator Truth Table
# #       a       b       a and b
# #       T       T       T
# #       T       F       F
# #       F       T       F
# #       F       F       F
# # sort of like multiplying where 1 is T and 0 is F
#
# is_raining = True
# is_sunny = True
#
# is_rainbow = is_raining and is_sunny # T and T = T
# print(f"There is a rainbow:{is_rainbow}")
#
# # Or Operator [or] : Operators on 2 boolean values. Only False if both values are False.
# # Otherwise True.
#
# # Or Operator Truth Table
# #       a       b       a or b
# #       T       T       T
# #       T       F       T
# #       F       T       T
# #       F       F       F
#
#
# has_good_grades = True
# over_18 =True
#
# discount = over_18 or has_good_grades
# print(f"There is a discount: {discount}")
#
# # [not Truth TABLE
# #      a       not a
# #      T       F
# #      F       T


temperature = 80
is_raining = False

is_snowing = False

if temperature > 75 and not is_raining:
    print("Wear shorts and a t-shirt!")
else:
    if temperature <= 32: or is_snowing:
        print("Wear a heavy coat and boots!")
else:
    print("Dress comfortably!")
temperature = 80
is_raining = False
is_snowing = False

if temperature > 80 and not is_raining:
    print("Wear shorts and a t-shirt!")
else:
    if temperature <= 25: or is_snowing:
   print("Wear a heavy coat and boots!")
if temperature <= 60 and is_raining:
    print("Dress comfortably!")
