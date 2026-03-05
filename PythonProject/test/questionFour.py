class customerRelationshipManagmenet:
    customerDict = {"name": "John Doe", "age": 32, "city": "New York"}
    print("customer Dictionary ", customerDict)

    # 2.	Add "email" and "phone" to the dictionary.
    customerDict["email"] = "john.doe@mastek.com"
    customerDict["phone"] = "+1 555-555-555"
    print("customer dictionary ", customerDict)

    # 3.	Print the customer’s "name" and "city" values.
    print("Customer's name is ", customerDict.get("name"))
    print("Customer's city is ", customerDict.get("city"))

    # 4.	Check whether the key "email" exists in the dictionary and print the result.
    if "email" in customerDict:
        print("Customer's email ", customerDict.get("email"), "exist in the dictionary.")
    else:
        print("Email key does not exist in the dictionary.")

    # 5.	Delete the "age" field from the dictionary.
    customerDict.pop("age")
    print("Delete the field from the dictionary", customerDict)

    # 6.	Print all dictionary keys, values, and items.
    print("Keys: ", customerDict.keys())
    print("Values:", customerDict.values())
    print("Items: ", customerDict.items())

    # 7.	Remove and print the last inserted key-value pair.
    last_item = customerDict.popitem()
    print("Removed item:", last_item)
    print("Updated dictionary:", customerDict)

    # 8.	Use .get() to access the key "membership" (which doesn’t exist).
    membership = customerDict.get("membership")
    print("Membership: ", membership)

    # 9.	Update the dictionary with a new field "address" set to "221B Baker Street".
    customerDict["address"] = "221B Baker Street"
    print("Customer's address is ", customerDict.get("address"))
