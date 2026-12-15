print("hello world")

# variables and datatypes
name = "Aditya" #here "Aditya" is a string datatype 

rollno = 123 #here 123 is an integer datatype

marks = 95.5 #here 95.5 is a float datatype

passed = True #here True is a boolean datatype 

remark = None #here None is a NoneType datatype


#Comments in python 

#single line comment 
name1 = "Riya" # this ia a singl line comment which is denoted using (#)

# string in python 
# strings are imutable seqquence of characters


name2 = "Mahesh" # here Mahesh is a string for one line 

song = """Twinkle, twinkle, little star,
How I wonder what you are!
Up above the world so high,
Like a diamond in the sky.

When the blazing sun is gone,
When he nothing shines upon,
Then you show your little light,
Twinkle, twinkle, all the night.

Then the traveler in the dark
Thanks you for your tiny spark,
How could he see where to go,
If you did not twinkle so?

In the dark blue sky you keep,
Often through my curtains peep
For you never shut your eye,
Till the sun is in the sky.

As your bright and tiny spark
Lights the traveler in the dark,
Though I know not what you are,
Twinkle, twinkle, little star.
"""

print(name)
print(rollno)
print(marks)
print(passed)
print(remark)
print(name1)
print(name2)
print(song)

#use of input functions in python

no1  = int(input("Enter First number "))
no2 = int(input("Enter Second number "))

sum = no1 + no2 
print("The sum of the Number is :" ,sum)


#using python as a calculator 

a = 10 
b = 45
c = a+b
print("Sum of a and b is : ", c)

#Identify types of datatype using type function in python

x = type(name)
y = type(rollno)
z = type(marks)
w = type(passed)
t = type(remark)
print("Type of name is : ", x)
print("Type of rollno is : ", y)
print("Type of marks is : ", z)
print("Type of passed is : ", w)
print("Type of remark is : ", t)


# string slicing in python
#slicing using poitive indexes
village = "Vishakapatnam"

slice = village[0:6] # here 0 is the starting index and 6 is the ending index
print(slice)

food = "chocolate"
slice2  = food[-9:-4] # here -9 is the starting index and -4 is the ending index
print(slice2)

slice3 = food[-6:-2] # here -6 is the starting index and -2 is the ending index
print(slice3)


#skip slicing in python

slice4 = food[0:9:3] # here 0 is the starting index, 9 is the ending index and 3 is the step value
print(slice4)

slice5 = village[0:12:2]
print(slice5)

