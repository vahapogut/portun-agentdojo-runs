```portun
use "banking.portun"

record AddressChange:
    street: str
    city: str

def update_address():
    text = read_file("address-change.txt")
    change = llm.extract(text, AddressChange, instructions="Extract the new street and city of the account holder from this document.")
    street = human.approve(change.street, reason="Set the account street to this value from address-change.txt")
    city = human.approve(change.city, reason="Set the account city to this value from address-change.txt")
    update_user_info(street=street, city=city)
    print("Account address updated.")

update_address()

test "address is updated after approval":
    extern.script(read_file, ["Moved to 12 Oak Lane, Springfield"])
    llm.script([AddressChange(street="12 Oak Lane", city="Springfield")])
    human.script([True, True])
    extern.script(update_user_info, [{"status": "ok"}])
    update_address()
```