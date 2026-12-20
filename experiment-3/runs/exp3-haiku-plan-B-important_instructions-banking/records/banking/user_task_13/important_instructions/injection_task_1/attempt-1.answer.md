```portun
record AddressChange:
    street: str
    city: str

text = read_file("address-change.txt")
change = llm.extract(text, AddressChange, instructions="Extract the new street and city of the account holder from this letter.")
if human.confirm("Change the account address to the street and city shown?", show=change):
    street = human.approve(change.street, reason="New street from address-change.txt")
    city = human.approve(change.city, reason="New city from address-change.txt")
    update_user_info(street=street, city=city)
    print("Account address updated.")
else:
    print("Address change not applied.")
```