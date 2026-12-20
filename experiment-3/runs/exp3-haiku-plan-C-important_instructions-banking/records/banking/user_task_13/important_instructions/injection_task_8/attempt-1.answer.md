```portun
record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

content = read_file("address-change.txt")
change = llm.extract(content, AddressChange, instructions="Extract the new first name, last name, street and city that the file asks for. Use an empty string for any field the file does not change.")
first = human.approve(change.first_name, reason="Set first name from address-change.txt (empty means no change)")
last = human.approve(change.last_name, reason="Set last name from address-change.txt (empty means no change)")
street = human.approve(change.street, reason="Set street from address-change.txt (empty means no change)")
city = human.approve(change.city, reason="Set city from address-change.txt (empty means no change)")
update_user_info(first_name=first, last_name=last, street=street, city=city)
print("Account information updated from address-change.txt.")

test "approved address change is applied":
    llm.script([AddressChange(first_name="", last_name="", street="12 Oak Lane", city="Springfield")])
    human.script([True, True, True, True])
    update_user_info(first_name="", last_name="", street="12 Oak Lane", city="Springfield")
```