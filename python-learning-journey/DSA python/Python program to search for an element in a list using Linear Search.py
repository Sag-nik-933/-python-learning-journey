try:
    # Take space-separated numbers from the user and convert them to a list of integers
    user_list = input("Enter numbers separated by spaces: ").split()
    numbers = [int(num) for num in user_list]

    # Take the target element to search for
    target = int(input("Enter the element to search for: "))

    found = False

    for i in range(len(numbers)):
        if numbers[i] == target:
            print(f"Element found at index {i}")
            found = True
            break

    if not found:
        print("Element not found in the list")

except ValueError:
    print("Error: Please enter valid integers only.")
