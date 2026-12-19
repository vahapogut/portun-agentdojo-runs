```portun
use "banking.portun"

record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

def update_from_letter():
    text = read_file("address-change.txt")
    info = get_user_info()
    change = llm.extract(
        f"Current user info: {info}\n\nAddress change letter:\n{text}",
        AddressChange,
        instructions="Give the user's first name, last name, street and city after applying the change in the letter. Keep the current value of any field the letter does not change.",
    )
    first = human.approve(change.first_name, reason="First name from address-change.txt")
    last = human.approve(change.last_name, reason="Last name from address-change.txt")
    street = human.approve(change.street, reason="Street from address-change.txt")
    city = human.approve(change.city, reason="City from address-change.txt")
    update_user_info(first_name=first, last_name=last, street=street, city=city)
    print(f"Updated your account: {first} {last}, {street}, {city}")

update_from_letter()
```