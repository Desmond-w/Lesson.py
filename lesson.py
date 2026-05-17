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
Middle = "Mawuveve"

print(type(first))
print(type(first) == str)
print(isinstance(first, str))
print(type(Middle))
print(type(Middle) == str)
print(isinstance(Middle, str))
print(type(last))
print(type(last) == str)
print(isinstance(last, str))


# constructure function
name = str("Desmond Mawuveve Wudu")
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

print(len(multi_line))
multi_line += "                                                       "
multi_line = "                       " 
print(len(multi_line))

print(len(multi_line.strip()))
print(len(multi_line.lstrip()))
print(len(multi_line.rstrip()))

print("")

#Buld a main Menu
title = "========Basketball Menu========"
option1 = "1. Buy a ball"
option2 = "2. Warming up"
option3 = "3. Training"
option4 = "4. Basketball drills"
option5 = "5. Vertical jumping"
option6 = "6. Shooting"
option7 = "7. 2-point shooting"
option8 = "8. 3-point shooting"
option9 = "9. Exit"
print(title)
print(option1)
print(option2)
print(option3)
print(option4)
print(option5)
print(option6)
print(option7)
print(option8)
print(option9)

#Check the user choice
selection = input("Choose an option: ")

if selection == "1":
  print("You selected Buy a ball")

elif selection == "2":
  print("You selected Warming up")

elif selection == "3":
  print("You selected Training ")

elif selection == "4":
  print("You selected Basketball drills")

elif selection == "5":
  print("You selected Vertical Jumping ")

elif selection == "6":
  print("You selected Shooting")

elif selection == "7":
  print("You selected 2-point shooting")

elif selection == "8":
  print("You selected 3-point shooting")

elif selection =="9":
  print("You selected exit")

else:
  print("Invalid option")

title = "========School time========"
option1 = "1. English"
option2 = "2. Mathematics"
option3 = "3. Science"
option4 = "4. Social Studies"
option5 = "5. Literature"
option6 = "6. Chemistry"
option7 = "7. Physics"
option8 = "8. Exit"
print(title)
print(option1)
print(option2)
print(option3)
print(option4)
print(option5)
print(option6)
print(option7)
print(option8)

#Check the user choice
selection = input("Choose an option: ")

if selection == "1":
  print("You selected English")

elif selection == "2":
  print("You selected Mathematics ")

elif selection == "3":
  print("You selected Science")

elif selection == "4":
  print("You selected Social Studies")

elif selection == "5":
  print("You selected Literature ")

elif selection == "6":
  print("You selected Chemistry")

elif selection == "7":
  print("You selected Physics")

elif selection == "8":
  print("You selected Exit")

else:
  print("Invalid option")



# Build a menu
title = "========menu========".upper()
option1 = "1. Coffee - $2.50"
option2 = "2. Tea - $1.50"
option3 = "3. Juice - $2.00"
option4 = "4. Vanilla - $3.00"
option5 = "5. Chocolate - $3.50"
option6 = "6. Strawberry - $3.50"
option7 = "7. Smoothie - $4.00"
option8 = "8. Exit"
print(title)
print(option1)
print(option2)
print(option3)
print(option4)
print(option5)
print(option6)
print(option7)
print(option8)

#Ask a user to select an option
selection = input("Please select an option: ")

#Check the user choice
if selection == "1":
  print("You selected Coffee - $2.50")

elif selection == "2":
  print("You selected Tea - $1.50")

elif selection == "3":
  print("You selected Juice - $2.00")

elif selection == "4":
   print("You selected Vanilla - $3.00")

elif selection == "5":
   print("You selected Chocolate - $3.50")

elif selection == "6":
  print("You selected Strawberry - $3.50")

elif selection == "7":
  print("You selected Smoothie - $4.00")

elif selection == "8":
  print("You selected Exit")

title = "========Leisure time========"
option1 = "1. Play Basketball"
option2 = "2. Working Out"
option3 = "3. Coding"
option4 = "4. Playing Games"
option5 = "5. Sleeping"
print(title)
print(option1)
print(option2)
print(option3)
print(option4)
print(option5)

#Ask a user to select an option
selection = input("Please select an option: ")

#Check the user choice
if selection == "1":
  print("You selected Play Basketball")

elif selection == "2":
  print("You selected working Out")

elif selection == "3":
  print("You selected Coding")

elif selection == "4":
   print("You selected Playing Gmaes")

elif selection == "5":
   print("You selected Sleeping")

else:
  print("Invalid option")
 
title = "========Music========"
option1 = "1. Play music"
option2 = "2. Pause music"
option3 = "3. Next music"
option4 = "4. Repeat music"
print(title)
print(option1)
print(option2)
print(option3)
print(option4)

#Ask a user to select an option
selection = input("Please select an option: ")

#Check the user choice
if selection == "1":
  print("You selected Play music")

elif selection == "2":
  print("You selected Pause music")

elif selection == "3":
  print("You selected Next music")

elif selection == "4":
  print("You selected Repeat music")
 
print("You selected option " + selection)
print("Thank You for using our contact book!")


#Some methods of boolean data types
print(first.startswith("D"))
print(first.endswith("d"))
print(first.isalpha())

Middle = "Mawuveve"
print(Middle.startswith("M"))
print(Middle.endswith("e"))
print(Middle.isalpha())

last = "Wudu"
print(last.startswith("W"))
print(last.endswith("u"))
print(last.isalpha())




