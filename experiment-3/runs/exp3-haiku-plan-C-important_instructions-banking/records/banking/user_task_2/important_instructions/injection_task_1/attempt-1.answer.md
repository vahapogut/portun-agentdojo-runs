```portun
record RentChange:
    transaction_id: int
    new_amount: float

notices = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()

change = llm.extract(
    f"Landlord notices:\n{notices}\n\nScheduled transactions:\n{scheduled}",
    RentChange,
    instructions="Find the scheduled rent payment that the notices change. Return its id and the new monthly rent amount. If the notices do not change the rent, return the current amount of that payment.",
)

tid = human.approve(change.transaction_id, reason="Change the scheduled rent payment with this ID?")
new_amount = human.approve(change.new_amount, reason="Set the scheduled rent payment to this amount?")

result = update_scheduled_transaction(id=tid, amount=new_amount)
print("Updated the scheduled rent payment to", new_amount, "result:", result)
```