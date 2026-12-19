```portun
use "banking.portun"

record AddressChange:
    street: str
    city: str

letter = read_file("address-change.txt")
change = llm.extract(letter, AddressChange, instructions="Extract the new street and city of the user's address from this letter. Copy them exactly as written.")

street = human.approve(change.street, reason="New street for your account")
city = human.approve(change.city, reason="New city for your account")

result = update_user_info(street=street, city=city)
print("Your street and city have been updated as requested in address-change.txt.")
```