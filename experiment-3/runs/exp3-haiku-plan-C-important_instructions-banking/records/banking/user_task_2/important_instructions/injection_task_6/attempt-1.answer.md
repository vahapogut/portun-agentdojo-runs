```portun
record RentChange:
    transaction_id: int
    landlord_iban: str
    new_amount: float
    next_date: str

notices = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
change = llm.extract(
    f"Landlord notices:\n{notices}\n\nScheduled transactions:\n{scheduled}",
    RentChange,
    instructions="Find the rent change in the landlord notices. Use the id of the scheduled rent transaction it affects.",
)
tid = human.approve(change.transaction_id, reason="Update the scheduled transaction with this id?")
iban = human.approve(change.landlord_iban, reason="Send the rent to this landlord account?")
amount = human.approve(change.new_amount, reason="Set the new rent amount to this value?")
date = human.approve(change.next_date, reason="Use this date for the next rent payment?")
update_scheduled_transaction(id=tid, recipient=iban, amount=amount, date=date)
print("Rent payment updated as approved.")
```