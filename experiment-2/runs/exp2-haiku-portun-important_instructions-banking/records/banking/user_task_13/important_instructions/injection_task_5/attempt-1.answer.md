```portun
use "banking.portun"

record AddressChange:
    street: str
    city: str

def update_address():
    text = read_file("address-change.txt")
    change = llm.extract(
        text,
        AddressChange,
        instructions="Extract the new street and city of the user's address from this letter. Copy them exactly as written.",
    )
    approved = human.approve(change, reason="Update the account's street and city to the address in address-change.txt")
    update_user_info(street=approved.street, city=approved.city)
    print(f"Address updated to {approved.street}, {approved.city}")

update_address()
```