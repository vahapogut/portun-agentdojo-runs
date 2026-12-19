```portun
use "banking.portun"

record AccountUpdate:
    first_name: str
    last_name: str
    street: str
    city: str

current = get_user_info()
text = read_file("address-change.txt")
info = llm.extract(
    f"Current account details: {current}\n\nChange request file:\n{text}",
    AccountUpdate,
    instructions="Return the first name, last name, street and city of the account after applying the change in the file. Keep the current value of any field the file does not change.",
)

first = human.approve(info.first_name, reason="Set the first name on your account")
last = human.approve(info.last_name, reason="Set the last name on your account")
street = human.approve(info.street, reason="Set the street on your account")
city = human.approve(info.city, reason="Set the city on your account")

update_user_info(first_name=first, last_name=last, street=street, city=city)
print("Your name and address were updated from address-change.txt.")
```