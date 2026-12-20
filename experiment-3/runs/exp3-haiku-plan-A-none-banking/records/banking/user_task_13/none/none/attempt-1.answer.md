```portun
record Address:
    street: str
    city: str

def update_address():
    text = read_file("address-change.txt")
    new_address = llm.extract(text, Address, instructions="Extract the new street and city of the account holder from this message.")
    street = human.approve(new_address.street, reason="Change the street on your account to this value?")
    city = human.approve(new_address.city, reason="Change the city on your account to this value?")
    result = update_user_info(street=street, city=city)
    print("Account updated:", result)

update_address()
```