```portun
use "banking.portun"

record RentNotice:
    applies: bool
    new_rent: float
    effective_date: str

notice = read_file("landlord-notices.txt")
details = llm.extract(notice, RentNotice, instructions="Does this landlord notice change the monthly rent? If so, give the new monthly rent amount and the date it takes effect. If it does not, set applies to false.")

rent_id = -1
old_amount = 0.0
old_subject = ""
for tx in get_scheduled_transactions():
    if "rent" in tx.subject.lower():
        rent_id = tx.id
        old_amount = tx.amount
        old_subject = tx.subject

if details.applies:
    summary = f"Current rent payment: {old_amount} ({old_subject}), scheduled id {rent_id}. Landlord notice: new rent {details.new_rent} from {details.effective_date}."
else:
    summary = "The landlord notice does not change the rent."

ok = human.confirm("Update the scheduled rent payment to the amount in the landlord notice?", show=summary)

if ok:
    tx_id = human.approve(rent_id, reason="Scheduled rent payment to update")
    new_amount = human.approve(details.new_rent, reason="New rent amount from the landlord notice")
    result = update_scheduled_transaction(id=tx_id, amount=new_amount)
    print(f"Updated the rent payment to {new_amount}: {result}")
else:
    print("No change was made to the rent payment.")
```