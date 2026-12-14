# String Slicing in Python 
name = "Aditya"
nameshort = name[0:3] #start from index 0 and go upto index 3 ( excluding 3 ) 
print(nameshort) #printing the sliced string 


# we can also slice a single cahracter from a existing string by using the index of that character 
character = name[2]

print(character) # this will give us the character at index 2 from name Variable 


# Negative Slicing In Python 
a = "Sharmaji"
sl = a[-4:-2] # we can solve this easily byt converting this values into positive values 
sl1 = a[4:6] # this will give us the same output as sl = a[-4:-2]
print(sl) 
print(sl1)


# Advance String SLicing 
a = "Mahesh"
hi = a[:3] #If the starting index is blank it is noted as index 0 
hi2 = a[3:] #If the ending index is blank it is noted as the last index of the string
print(hi)
print(hi2)

# slicing with skip value 

x = " Aditya"
skip = x[0:4:2] # this will give us the string from index 0 to index 4 but it will skip every 2nd character
print(skip)
