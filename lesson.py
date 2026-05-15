line01 = "********************"
line02 = "*                  *"
line03 = "*      WELCOME     *"
line04 = "*        TO        *"
line05 = "*     PYTHON!      *"
line02 = "*                  *"
line01 = "********************"


print(line01)
print(line02) 
print(line03)
print(line04)
print(line05)
print(line02)
print(line01)

meaning = 50
print ("meaning")

if meaning > 50:
  print ("It is a good answer")

else:
  print ("It is a bad answer")


temperature = 50
if temperature > 50:
  print ("It is hot outside")

elif temperature < 50:
  print ("It is cold outside")

else:  print ("It is perfect outside")


# Teanary operators
print ("It is a good answer") if meaning > 50 else print ("It is a bad answer")
print ("It is hot outside") if temperature > 50 else print ("It is cold outside") if temperature < 50 else print ("It is perfect outside")


# String data types

# Literal string
first = "Desmond"
last = "Wudu"

print(type(first))
print(type(first) == str)
print(isinstance(first, str))
print(type(last))
print(type(last) == str)
print(isinstance(last, str))

# constructure function
name = str("Desmond Wudu")
print(type(first))
print(type(first) == str)
print(isinstance(first, str))

# String concatenation
full_name = first + " " + last
print(full_name)

full_name += "!"
print(full_name)

# Casting a number to a string
decade = 2016
print(type(decade))
print(decade)

decade = str(decade)
print(type(decade))
print(decade)

statement = "I love playing Basketball from the year " + decade + " and I will never stop loving it and playing it!"
print(statement)

# Multi-line string
multi_line = """"
Hello, Unc                           

I was just checking in to see how you are doing.           

             Hope are good.

Just telling this is the link i used to watch the basics of python: https://www.youtube.com/watch?v=INGJh9DEaBM.

"""
print(multi_line)

# String Methods
print(full_name)
print(full_name.upper())
print(full_name.lower())
print(full_name)

print(multi_line.title())
print(multi_line.replace("Hope are good.", "Hope you are good."))
print(multi_line)