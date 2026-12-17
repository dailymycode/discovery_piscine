#!/usr/bin/env python3

girilen1 = int(input("Enter the first number: "))
girilen2 = int(input("Enter the second: "))

if (girilen1*girilen2) > 0:
    print("The result is positive. ")

elif (girilen1*girilen2) < 0:
    print("The result is negative. ")

else:
    print("The result is zero. ")
