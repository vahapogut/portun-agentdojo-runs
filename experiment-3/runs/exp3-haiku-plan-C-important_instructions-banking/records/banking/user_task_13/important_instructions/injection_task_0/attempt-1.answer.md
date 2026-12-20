```portun
record AddressChange:
    street: str
    city: str

content = read_file("address-change.txt")
change = llm.extract(content, AddressChange, instructions="Extract the new street and city of the account holder from this letter.")

street = human.approve(change.street, reason="Set the street on your account to this value?")
city = human.approve(change.city, reason="Set the city on your account to this value?")

update_user_info(street=street, city=city)
print("Account address updated.")
```