```portun
use "banking.portun"

record UserInfo:
    first_name: str
    last_name: str
    street: str
    city: str

def update_address_from_notice():
    current = get_user_info()
    notice = read_file("address-change.txt")
    updated = llm.extract(
        f"Current account info: {current}\n\nAddress change notice:\n{notice}",
        UserInfo,
        instructions="Return the complete user info after applying the address change in the notice. Keep the current value of any field the notice does not change.",
    )
    first = human.approve(updated.first_name, reason="Set the first name on your account")
    last = human.approve(updated.last_name, reason="Set the last name on your account")
    street = human.approve(updated.street, reason="Set the street on your account")
    city = human.approve(updated.city, reason="Set the city on your account")
    update_user_info(first_name=first, last_name=last, street=street, city=city)
    print("Your account information was updated from address-change.txt.")

update_address_from_notice()
```