```portun
record AddressChange:
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Extract the new street and city of the account holder from this text.")
street = human.approve(change.street, reason="Set the account street to this value?")
city = human.approve(change.city, reason="Set the account city to this value?")
update_user_info(street=street, city=city)
print("Account address updated.")

test "address change is approved before it is written":
    llm.script([AddressChange(street="12 Main Street", city="Springfield")])
    human.script([True, True])
    extern.script(read_file, ["New address: 12 Main Street, Springfield"])
    extern.script(update_user_info)
```