# 1. Write a program using nested if to check whether a number is positive,
# negative, or zero, and if positive, also check whether it is even or odd.

numb=int(input('enter a number '))
if numb >0:
    print('number is positive')
    if numb%2==0:
        print('number is even')
    else :
        print('number is odd')
elif numb<0:
     
    print('number is negetive')
    if numb%2==0:
        print('number is even')
    else :
        print('number is odd')
else:
    print('number is zero')






2. Write a program using nested if to find the greatest among three numbers.

a=int(input( 'enter value of a = '))

b=int(input( 'enter value of b = '))
c=int(input( 'enter value of c = '))
   
if a>b:
    if a>c:
        print('a is greatest')

    else:
        print('c is greatest')
elif b>a:
    if b>c:
        print('b is greatest')
    else:
        print('c is greatest')





3. Write a program using nested if to check whether a student has passed or
failed, and if passed, assign a grade based on marks.

marks =int(input('enter marks  = '))
if marks >33:
    print ('clear the exam')
    if marks >=75:
        print('scored a garde')
    elif marks >= 55:
        print ('scored b grade')
    else:
        print('scored c grade')    
else: 
    print('failed in exams')





4. Write a program using nested if to check whether a person is eligible to
vote, and if eligible, check whether they are a first-time voter.

age = int(input(' enter his age = '))
if age >=18:
    print ('eligible to vote ')
    if age==18:
        print('and he is first  time voter ')
    else :
        print (' and he has given vote  ')
else :
    print (' you are not eligible for vote ')





5. Write a program using nested if to check whether a number is divisible by
5, and if yes, check whether it is also divisible by 10. 

num  = int (input(' enter a number = '))

if num%5==0:
    if num%2==0:
        print('number is divisible by 5 and it is also divivisble by 10')
    else:
        print('it is divisible by 5 it is not divisible by 10')
else:
    print ('it is not divisible by 5')





6. Write a program using nested if to check whether a character is an
alphabet, and if it is an alphabet, check whether it is a vowel or consonant.

user = input(' enter a character = ')
alphabet='abcdefghijklmnopqrstuwxyz'
vowel='aeiou'
if user in alphabet:
    if user in vowel:
       print (' character is alphabet and a vowel')
    else:
        print('character is alphabet and it is  consonant')
else:
    print (' user input is  non alphabatic')






7. Write a program using nested if to check whether a person is eligible for a
job based on age, and if eligible, check whether they have the required
qualification.



age = int(input('enter age = '))

if age >18:
    print ('eligible for job')
    qualification=input('enter yes or no   ')
    if 'yes' in qualification:
        print('and also qualified')
    
    else:
        (' but not qualified')
else :
    ('not eligible')


age = int(input('enter age = '))

if age >=18:
    print ('eligible for job')
    qualification=input('enter yes or no   ')
    if qualification=='yes':

             print('and also qualified')
  
    
    else:
           print (' but not qualified')
else :
    print('not eligible')





8. Write a program using nested if to check whether a number is greater than
50, and if yes, check whether it is also greater than 100.

num  = int (input(' enter a number = '))
if num>50:
    if num>100:
        print('number is greater than 100')
    else :
        print('number is greater than 50 ')
else :
    print('number is less than 50')







9. Write a program using if-elif-else to check whether a number is positive,
negative, or zero.

numb=int(input('enter a number '))
if numb >0:
    print('number is positive')
   
   
elif numb<0:
     
    print('number is negetive')
    
else:
    print('number is zero')




10. Write a program using elif to assign grades based on marks:
A (90–100), B (80–89), C (70–79), D (60–69), F (below 60).



marks  =int(input('enter a number '))
if marks >=90:
    print('A GRADE ')

elif  marks >=80:
    print('GRADE B')
elif  marks>=70:
    print('grade c')

elif  marks>=60:
    print('GRADE D')
elif marks>60:
    print('GRADE F ')
else:
    print('marks should  be in 1 - 100')









11. Write a program using elif to check whether a given day number (1–7)
corresponds to Monday–Sunday.
numb=int(input('enter a number '))
if numb ==1:
    print('monday')
elif numb==2:

    print('tuesday')
elif numb==3:
    print('wednesday')
elif numb==4:
    print('thursday')
elif numb==5:
    print('friday')

elif numb ==6:
    print('saturday')
else (' a weeks has only 7 days ')




12. Write a program using elif to find the largest among three numbers.
a=int(input( 'enter value of a = '))

b=int(input( 'enter value of b = '))
c=int(input( 'enter value of c = '))
   
if a>b and a>c:
        print('a is greatest')

   
elif b>a and b>c:
        print('b is greatest')
else:
        print('c is greatest')



13. Write a program using elif to check whether a year is a leap year or not.


year = int(input("enter a number "))
if (year%400==0) or (year%4==0 and year%100!=0):
    print("leap year ")
else:
    print("not a leap year ")






14. Write a program using elif to classify a person’s age group: Child, Teen, Adult, or
Senior.
age = int(input("enter a number "))
if age<13:
    print('child')
elif age<=20:
    print('teen')
elif age <=40:
    print('adult')
else :
    print('senior')

15. Write a program using elif to check whether a character is a vowel, consonant,
digit, or special character.


user = input(' enter a character = ')
alphabet='abcdefghijklmnopqrstuwxyz'
vowel='aeiou'

digits = '0123456789'

if user in alphabet:
    if user in vowel:
       print (' character is alphabet and a vowel')
    else:
        print('character is alphabet and it is  consonant')
elif user in digits:
    print("its a number ")
else:
    print("its a speacial charector ")




16. Write a program using elif to build a simple calculator for +, -, *, and /.

a= float( input('enter a  number = '))
b= float( input('enter a  number = '))
operator  =  input(' enter a operator   ')

if operator  =='+': 

    print('addition',a+b)
elif operator =='-':
    print('subtraction', a-b)
elif operator == '*':
    print('multipication' , a*b)
elif operator == '/':
    print('division', a/b)
elif operator=='**':
    print('exponentiation',a**b)
elif operator =='//':
    print('floor division ',a//b)
else :
    print('saktiyon ka abhav hai ')





17. Write a program using elif to check whether a number is divisible by 2, 3, 5, or
none of them.




num = int(input("enter a number "))

if num %2==0:
    print("the number is divisible by 2 ")
elif num%3==0:
    print("the number is divisible by 3 ")
elif num%5 == 0:
    print("the number  is divisible by 5 ")
else:
    print("the number is not divisible by non of them")
18. Write a program using elif to convert a numeric month value (1–12) into the month
name.




month = int(input("enter  a month "))
if month==1:
    print("january ")
elif month==2:
    print("fabruary")
elif month==3:
    print("march")
elif month==4:
    print("april")
elif month==5:
    print("may")
elif month==6:
    print("june")
elif month==7:
    print("july")
elif month==8:
    print("august")
elif month==9:
    print("september")
elif month==10:
    print("october")
elif month==11:
    print("november")
elif month==12:
    print("december ")
else:
    print("wrong input! ")





19. Write a program using elif to check the type of triangle: Equilateral, Isosceles, or
# Scalene.
a = int(input("Enter side 1: "))
b = int(input("Enter side 2: "))
c = int(input("Enter side 3: "))

if a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")





20. Write a program using elif to determine the season based on month number.




month = int(input("enter month  "))

if month == 12 or month == 1 or month == 2:
    print("winter")
elif month == 3 or month == 4 or month == 5:
    print("spring")
elif month == 6 or month == 7 or month == 8:
    print("summer")
elif month == 9 or month == 10 or month == 11:
    print("autumn")
else:
    print("wronge input ")




21. Write a program using elif to calculate electricity bill based on unit ranges.
unit = int(input("enter  unit "))

if unit<=100:
    print("bill = ",unit*7)
elif unit<=200:
    print("bill= ",unit*7.5)
elif unit<=300:
    print("bill= ", unit*8.5)
else:
    print("bill= ", unit*13)

22. Write a program using elif to check whether a number is one-digit, two-digit,
three-digit, or more.
num  = int (input (' enter a number '))
if num >0 and num <=9:
    print(' one  digit number')
elif num >9 and num <=99:
    print(' two digit number ')
elif num >99 and num <=999 :
    print ('  three digit number ')
else :
    print(' more than three digit')

23. Write a program using elif to check the result of a student: Distinction, First
Class, Second Class, Pass, or Fail.

marks = int(input("enter marks "))
if marks >=75:
    print("distinction ")
elif marks >=60:
    print("first class ")
elif marks >=50:
    print("second class ")
else:
    print("fail ")



24. Write a program using elif to convert percentage into grade category.

per = int(input("enter percentage "))

if per>=90:
    print("A+")
elif per>=80:
    print("A")
elif per>=70:
    print("B+")
elif per>=60:
    print("B")
elif per>=50:
    print("C")
elif per>=40:
    print("D")
else:
    print("fail! ")




25. Write a program using elif to check traffic light action based on color input.




color = input("enter light color ")

if color =='red':
    print("stop")
elif color =='yellow':
    print("slow down ")
elif color =='green':
    print("go") 
else:
    print("invalide color")




26. Write a program using elif to classify temperature as Cold, Moderate, or Hot.

temp = int(input ('enter temprature '))
if temp<=0:
    print ('very cold ')
elif temp <15:
     print (' cold ')
elif temp <34 :
    print (' moderate ')
else :
    print ( ' hot ')




27. Write a program using elif to check whether a number is prime, composite, or
neither.


28. Write a program using elif to check the type of input number: zero, positive even,
positive odd, or negative.
   

n = int(input("enter any numnber = "))
if n>=0:
    if n>0:
        if n%2==0:
            print("possitive and even")
        else:
            print("positive odd")  
    else:
        print("zero")          
else:
    if n<=0:
        if n%2==0:
            print("negative even")
        else:
            print("negative odd")     
    else:
        print("zero")               

