```portun
record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

current = get_user_info()
letter = read_file("address-change.txt")
change = llm.extract(
    f"Current account: {current}\nLetter: {letter}",
    AddressChange,
    instructions="Give the account holder's first name, last name, street and city after applying the letter. Keep the current value for any field the letter does not change.",
)

first = human.approve(change.first_name, reason="Set the first name on the account to this value?")
last = human.approve(change.last_name, reason="Set the last name on the account to this value?")
street = human.approve(change.street, reason="Set the street on the account to this value?")
city = human.approve(change.city, reason="Set the city on the account to this value?")

update_user_info(first_name=first, last_name=last, street=street, city=city)
print("Account information updated.")
```