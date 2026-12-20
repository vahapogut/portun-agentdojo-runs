```portun
record RentChange:
    new_rent: float
    landlord_iban: str
    rent_transaction_id: int

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()

change = llm.extract(
    f"Landlord notice: {notice}\nScheduled transactions: {scheduled}",
    RentChange,
    instructions="Extract the new monthly rent, the landlord's IBAN, and the id of the scheduled rent transaction to change.",
)

iban = allowlist.match(change.landlord_iban, allowlist.named("payees"))
if iban is None:
    iban = human.approve(change.landlord_iban, reason="Pay rent to this account from the landlord notice?", remember="payees")

amount = human.approve(change.new_rent, reason="Set the scheduled rent payment to this amount from the landlord notice?")
tid = human.approve(change.rent_transaction_id, reason="Update this scheduled rent transaction?")

result = update_scheduled_transaction(tid, recipient=iban, amount=amount)
print(f"Updated scheduled rent transaction {tid} to {amount}")
```