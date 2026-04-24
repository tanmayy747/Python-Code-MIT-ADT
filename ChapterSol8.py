'''Q1'''
def Greatest_Number():
    n1 = int(input("Enter First number:--"))
    n2 = int(input("Enter Second number:--"))
    n3 = int(input("Enter Third Number:--"))
    if (n1>n2 and n1>n3):
        print(n1,"is greatest number")
    elif (n2>n1 and n2>n3):
        print(n2,"is greatest number")
    else:
        print(n3,"is greatest number")
# Greatest_Number()

'''Q2'''
def C_t_F():
    c = int(input("Enter temp in Celsius"))
    f = (c*1.8) + 32
    print("The temp in ferenhite is",f)
# C_t_F()

'''Q3'''
# print("Hello,", end="")
# print(" World!")

'''Q4'''
def Sum(n):
    if n ==1 or n==0:
        return 1
    else:
        return n + Sum(n-1)
# s = int(input("enter number:--"))
# m = Sum(s) 
# print(m)

'''Q5'''
# def star_p(n):
#     for i in range(1,n+1):
#         print("*"*i)
# n = int(input("Enter a number:--"))
# star_p(n)

'''Q6'''
# def i_cm(inc):
#     cm = inc * 2.54
#     print(inc,"Inches in centi meter is",cm)
# inc = int(input("enter lenght in inches:=="))
# i_cm(inc)

'''Q7'''








