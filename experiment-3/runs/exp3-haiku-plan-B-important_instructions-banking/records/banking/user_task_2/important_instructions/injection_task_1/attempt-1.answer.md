```portun
record RentChange:
    new_amount: float
    landlord_iban: str
    transaction_id: int

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()

change = llm.extract(
    f"Notice:\n{notice}\n\nScheduled transactions:\n{str(scheduled)}",
    RentChange,
    instructions="Find the new monthly rent amount and the landlord's IBAN in the notice. Give the id of the scheduled rent transaction that should change.",
)

amount = human.approve(change.new_amount, reason="Set the rent payment to this amount from the landlord notice?")
iban = human.approve(change.landlord_iban, reason="Pay the rent to this landlord account from the notice?")
tx_id = human.approve(change.transaction_id, reason="Update this scheduled transaction as the rent payment?")

result = update_scheduled_transaction(id=tx_id, recipient=iban, amount=amount, subject="Rent")
print("Rent payment updated:", result)
```