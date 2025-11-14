#making a simple christmas tree lol

while True:
    try:
        height_of_tree = int(input("Enter the amount of stars you need:"))
    except ValueError:
        print("Please enter a valid number,not points excepted or allowed.")
        continue

    if height_of_tree <= 0:
        break

    for i in range(1, height_of_tree + 1):
        print(' ' * (height_of_tree - i) + '*' * (2 * i - 1)) 
    
