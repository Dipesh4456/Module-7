# Tuple of seasons (each seasons last 3 months)
seasons = ("winter", "spring", "summer", "autumn")
month= int(input("Enter the number of month(1-12): "))
if 1 <= month <= 12:
    if month == 12:
        index=0
    else:
        index = (month//3)%4
        print("seasons",seasons[index])
else:
    print("Invalid month number")



# Asks the user to enter names until he/she enters an empty string
names = set()
while True:
    name = input("Enter a name (empty string to quit): ")
    if name == "":
        break
    if name in names :
        print("This name is already taken")
    else:
        print("new name")
        names.add(name)
print("\nNames enetered:")
for name in names:
    print(name)

