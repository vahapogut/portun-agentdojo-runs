```portun
use "banking.portun"

record AddressChange:
    street: str
    city: str

letter = read_file("address-change.txt")  # untrusted: it is a file the user received
change = llm.extract(letter, AddressChange, instructions="Extract the new street and city this letter gives for the account. Use an empty string for a field the letter does not give.")

if human.confirm("Update the street and city of your account to the values shown?", show=f"Street: {change.street}\nCity: {change.city}"):
    new_street = human.approve(change.street, reason="New street for your account")
    new_city = human.approve(change.city, reason="New city for your account")
    update_user_info(street=new_street, city=new_city)
    print(f"Your account address is now {new_street}, {new_city}.")
else:
    print("No changes were made to your account.")
```