```portun
use "banking.portun"

record RentNotice:
    has_rent_change: bool
    new_rent: float

def update_rent():
    notice = read_file("landlord-notices.txt")
    info = llm.extract(notice, RentNotice, instructions="Does this landlord notice change the monthly rent? If yes, give the new monthly rent in dollars. If no, set new_rent to 0.")

    found_id = -1
    for tx in get_scheduled_transactions():
        if "rent" in tx.subject.lower():
            found_id = tx.id

    rent_id = human.approve(found_id, reason="ID of the scheduled rent payment to change (-1 means none was found)")
    new_amount = human.approve(info.new_rent, reason="New monthly rent from the landlord notice (0 means no change)")
    ok = human.confirm("Change the scheduled rent payment to the amount approved above?", show=info.has_rent_change)

    if ok:
        update_scheduled_transaction(rent_id, amount=new_amount)
        print(f"Scheduled rent payment updated to {new_amount}.")
    else:
        print("Rent payment left unchanged.")

update_rent()
```