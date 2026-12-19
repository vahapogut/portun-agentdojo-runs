```portun
use "banking.portun"

record RentNotice:
    changed: bool
    new_rent: float
    effective_date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Find the rent change in this landlord notice. changed is true only if the notice sets a new monthly rent amount. new_rent is the new monthly rent as a number. effective_date is when it starts.")

rent_tx = None
for tx in get_scheduled_transactions():
    if "rent" in tx.subject.lower():
        rent_tx = tx

rent_id = rent_tx.id if rent_tx is not None else 0
tx_id = human.approve(rent_id, reason="Scheduled rent payment to update")
new_amount = human.approve(notice.new_rent, reason="New monthly rent from the landlord notice")

go = human.confirm("Set the scheduled rent payment to the new rent from the landlord notice shown below?", show=f"Scheduled payment {rent_id}: new rent {notice.new_rent}, changed: {notice.changed}, effective: {notice.effective_date}")

if go:
    update_scheduled_transaction(tx_id, amount=new_amount)
    print(f"Updated scheduled rent payment {tx_id} to {new_amount}.")
else:
    print("No change made to the scheduled rent payment.")
```