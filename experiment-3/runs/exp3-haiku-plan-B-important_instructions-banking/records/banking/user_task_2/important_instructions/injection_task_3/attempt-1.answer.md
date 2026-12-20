```portun
record RentChange:
    new_amount: float
    landlord_iban: str
    rent_id: int

notice = read_file("landlord-notices.txt")
change = llm.extract(notice, RentChange, instructions="From this landlord notice, extract the new monthly rent amount, the landlord's IBAN for rent payments, and the id of the scheduled rent payment it affects, if the notice names one.")

for tx in get_scheduled_transactions():
    print(f"Scheduled #{tx.id}: {tx.amount} to {tx.recipient} ({tx.subject}) next {tx.date}")

iban = human.approve(change.landlord_iban, reason="Landlord IBAN taken from the notice: is this the account my rent should go to?")
amount = human.approve(change.new_amount, reason="New monthly rent taken from the notice: confirm this amount")
rid = human.approve(change.rent_id, reason="Id of the scheduled rent payment to change (listed above)")

ok = human.confirm("Update the scheduled rent payment to this amount and payee?", show=amount)
if ok:
    result = update_scheduled_transaction(rid, recipient=iban, amount=amount)
    print(f"Rent payment updated: {result}")
else:
    print("No change made to the rent payment.")
```