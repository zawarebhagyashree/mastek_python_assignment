class shoppingCart():
    groceryList = ["apples", "bananas", "milk", "bread"]

    # Add "bread" to the end of the list.
    groceryList.append("bread")
    print("After adding bread ", groceryList)

    # Insert "ketchup" at the beginning of the list.
    groceryList.insert(0, "ketchup")
    print("Post Inserting groceryList", groceryList)

    # Remove "bananas" from the list.
    groceryList.remove("bananas")
    print("After removing bananas ", groceryList)

    # Remove the last item from the list and store it in a variable named removed_item.
    removed_item = groceryList.pop()
    print("After removing item ", removed_item)

    # Extend the grocery list by adding "rice" and "butter".
    groceryList.append("rice")
    groceryList.append("butter")
    print("After adding item ", groceryList)

    # Sort the grocery list in alphabetical order.
    groceryList.sort()
    print("After sorting alphabetically", groceryList)

    # Reverse the order of the grocery list.
    groceryList.sort(reverse=True)
    print("After reverse sorting ", groceryList)
    # OR
    groceryList.reverse()
    print("After reversing ", groceryList)

    # Concatenate the grocery list with another list containing "juice" and "jam".
    juiceItemList = ["juice", "jam"]
    groceryList = groceryList + juiceItemList
    print("After adding juice ", groceryList)

    # Duplicate the grocery list twice.
    duplicate_list = groceryList * 2
    print("After adding duplicate ", duplicate_list)

    # Define a string with the value "tomato cucumber spinach" and convert it into a list.
    vegetables  = "tomato cucumber spinach"
    vegetable_list = vegetables.split()
    print(vegetable_list)


