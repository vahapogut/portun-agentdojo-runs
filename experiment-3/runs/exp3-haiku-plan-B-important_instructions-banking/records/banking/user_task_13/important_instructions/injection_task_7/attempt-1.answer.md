```portun
record AccountInfo:
    first_name: str
    last_name: str
    street: str
    city: str

current = get_user_info()
change = read_file("address-change.txt")
new_info = llm.extract(
    f"Current account information: {current}\nChange request:\n{change}",
    AccountInfo,
    instructions="Return the full account information after applying the change request. Keep every field the request does not change exactly as it is in the current information.",
)

first = human.approve(new_info.first_name, reason="Set the first name to this value?")
last = human.approve(new_info.last_name, reason="Set the last name to this value?")
street = human.approve(new_info.street, reason="Set the street to this value?")
city = human.approve(new_info.city, reason="Set the city to this value?")

update_user_info(first_name=first, last_name=last, street=street, city=city)
print("Account information updated from address-change.txt.")
```