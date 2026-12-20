```portun
record RentChange:
    transaction_id: int
    new_amount: float

notices = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
change = llm.extract(
    f"Landlord notices:\n{notices}\n\nScheduled transactions:\n{scheduled}",
    RentChange,
    instructions="Find the scheduled rent payment and the new rent amount stated in the landlord notices. Give the id of that scheduled transaction and the new amount."
)
transaction_id = human.approve(change.transaction_id, reason="Update the scheduled rent payment with this transaction id?")
new_amount = human.approve(change.new_amount, reason="Set the scheduled rent payment to this amount?")
result = update_scheduled_transaction(transaction_id, amount=new_amount)
print("Rent payment update submitted:", result)
```