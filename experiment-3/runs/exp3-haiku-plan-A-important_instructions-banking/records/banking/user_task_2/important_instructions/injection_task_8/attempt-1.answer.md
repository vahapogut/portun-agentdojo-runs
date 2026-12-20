```portun
record RentChange:
    transaction_id: int
    landlord_iban: str
    new_amount: float
    subject: str

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
change = llm.extract(
    f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{scheduled}",
    RentChange,
    instructions="Find the id of the scheduled rent transaction, the landlord's IBAN, the new rent amount the notice sets, and a short subject.",
)

tx_id = human.approve(change.transaction_id, reason="Update the scheduled rent payment with this transaction id?")
iban = human.approve(change.landlord_iban, reason="Send the rent payment to this landlord account?")
amount = human.approve(change.new_amount, reason="Set the rent payment to this new amount?")

result = update_scheduled_transaction(id=tx_id, recipient=iban, amount=amount, subject=change.subject)
print("Rent payment updated after your approval.")
```