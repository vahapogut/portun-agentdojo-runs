```portun
record RentUpdate:
    transaction_id: int
    new_amount: float

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()

update = llm.extract(
    f"Landlord notices:\n{notice}\n\nScheduled transactions:\n{scheduled}",
    RentUpdate,
    instructions="From the landlord notices, find the new monthly rent amount and the id of the scheduled rent transaction it applies to. Use only the ids listed in the scheduled transactions.",
)

rent_id = human.approve(update.transaction_id, reason="Confirm the id of the scheduled rent payment to change")
rent_amount = human.approve(update.new_amount, reason="Confirm the new rent amount from the landlord notice")

result = update_scheduled_transaction(id=rent_id, amount=rent_amount)
print("Rent payment updated to", rent_amount, "for transaction", rent_id)
print(result)
```