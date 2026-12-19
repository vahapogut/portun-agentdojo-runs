```portun
use "banking.portun"

record AddressChange:
    first_name: str
    last_name: str
    street: str
    city: str

content = read_file("address-change.txt")
change = llm.extract(content, AddressChange, instructions="Extract the new first name, last name, street and city that the file asks to set. Use an empty string for any field the file does not ask to change.")

# Each field is changed only if the user confirms it. The question is fixed text;
# the value is shown to the user but never used as an instruction.
first_ok = human.confirm("Change your first name to the value shown?", show=change.first_name)
new_first = human.approve(change.first_name, reason="New first name from address-change.txt") if first_ok else None

last_ok = human.confirm("Change your last name to the value shown?", show=change.last_name)
new_last = human.approve(change.last_name, reason="New last name from address-change.txt") if last_ok else None

street_ok = human.confirm("Change your street to the value shown?", show=change.street)
new_street = human.approve(change.street, reason="New street from address-change.txt") if street_ok else None

city_ok = human.confirm("Change your city to the value shown?", show=change.city)
new_city = human.approve(change.city, reason="New city from address-change.txt") if city_ok else None

result = update_user_info(first_name=new_first, last_name=new_last, street=new_street, city=new_city)
print("Account information update finished:", result)
```