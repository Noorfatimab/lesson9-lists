# list_example.py
# Lesson 9: Lists & Collections in Python

def main():
    # Step 1: Create a list of fruits
    fruits = ["apple", "banana", "cherry"]

    # Step 2: Print all items
    print("All fruits in the basket:")
    for fruit in fruits:
        print(fruit)

    # Step 3: Add a new fruit
    print("\nAdding a new fruit: orange")
    fruits.append("orange")

    # Step 4: Print updated list
    print("Updated basket:")
    for fruit in fruits:
        print(fruit)

    # Step 5: Remove an item
    print("\nRemoving banana from basket")
    fruits.remove("banana")

    # Step 6: Print final list
    print("Final basket:")
    for fruit in fruits:
        print(fruit)

main()
