# personal_information_manager
# My first Python project

# Step 1: Welcome message
print("=" * 40)
print("   PERSONAL INFORMATION MANAGER")
print("=" * 40)

# Step 2: Store static information
name = "Ruthvika"
age = 20
city = "India"
hobby = "Drawing"

# Step 3: Get user input
print("\nPlease tell me about yourself:")

favorite_food = input("What's your favorite food? ").strip()

while favorite_food == "":
    print("Please enter a valid food!")
    favorite_food = input("What's your favorite food? ").strip()

favorite_color = input("What's your favorite color? ").strip()

while favorite_color == "":
    print("Please enter a valid color!")
    favorite_color = input("What's your favorite color? ").strip()

# Step 4: Calculate age in months
age_in_months = age * 12

# Step 5: Display information
print("\n" + "=" * 40)
print("        YOUR INFORMATION")
print("=" * 40)

print(f"Name: {name}")
print(f"Age: {age} years ({age_in_months} months)")
print(f"City: {city}")
print(f"Hobby: {hobby}")
print(f"Favorite Food: {favorite_food.title()}")
print(f"Favorite Color: {favorite_color.title()}")

# Step 6: Goodbye message
print("\n" + "=" * 40)
print("Thanks for using this program!")
print("=" * 40)
