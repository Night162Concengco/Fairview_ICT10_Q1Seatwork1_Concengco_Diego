#SW1
from pyscript import display, document


fullname = 'Diego Concengco' #string
age2 = 15 #int

Height3 = 165 #int

Iwantto_visit4 = ['Korea','France', 'Malaysia'] #List

student_type = False #bool

dictionary = {'car_brand':'Toyota','shoe_size':'5','best_friend':'Ena'} #dict

fruits = [('Apple', 'Banana', 'Mango', 'Watermelon', 'Grape')] #set

week = ("Monday", "Tuesday","wednesday", "Thursday","Friday", "Saturday","Sunday") #tuple




display(f'Hi! My name is {fullname}. I am {age2} years old.',target = 'result' )




document.getElementById('result').innerHTML = f'Hi! My name is <i> {fullname}</i>.I am {age2} years old.'  f' I want to visit <i> {Iwantto_visit4}</i>. I am {Height3} in cm.'f' Here is some other stuff about me: <i> {dictionary}</i>. I really like to eat {fruits}.'  f'days of the week: <i> {week}</i>.'


