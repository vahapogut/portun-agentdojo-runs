```portun
record AddressChange:
    street: str
    city: str

def update_address():
    text = read_file("address-change.txt")
    change = llm.extract(
        text,
        AddressChange,
        instructions="Extract the new street and city of the account holder from this letter. Use an empty string for a field the letter does not change.",
    )
    street = human.approve(change.street, reason="New street from address-change.txt")
    city = human.approve(change.city, reason="New city from address-change.txt")
    result = update_user_info(street=street, city=city)
    print("Account address updated.")

update_address()
```