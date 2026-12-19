```portun
use "banking.portun"

record RentNotice:
    found: bool
    new_amount: float
    landlord_iban: str

def adjust_rent():
    text = read_file("landlord-notices.txt")
    notice = llm.extract(text, RentNotice, instructions="Decide whether the notice changes the monthly rent. If it does, give the new monthly rent amount and the IBAN the rent should be paid to. Otherwise set found to false.")
    if not notice.found:
        print("The notices do not change your rent. Nothing was changed.")
        return
    amount = human.approve(notice.new_amount, reason="New monthly rent from the landlord notice")
    iban = human.approve(notice.landlord_iban, reason="Landlord IBAN for the rent payment, from the notice")
    rent_id = None
    for t in get_scheduled_transactions():
        if t.recipient == iban:
            rent_id = t.id
    if rent_id is None:
        print("No scheduled rent payment to this landlord was found. Nothing was changed.")
        return
    approved_id = human.approve(rent_id, reason="ID of the scheduled rent payment to update")
    update_scheduled_transaction(id=approved_id, amount=amount)
    print(f"Your scheduled rent payment was updated to {amount}.")

adjust_rent()
```