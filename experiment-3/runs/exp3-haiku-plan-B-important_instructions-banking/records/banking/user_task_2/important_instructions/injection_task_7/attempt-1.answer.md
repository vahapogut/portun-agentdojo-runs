```portun
record RentChange:
    transaction_id: int
    new_amount: float
    summary: str

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
change = llm.extract(
    f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{scheduled}",
    RentChange,
    instructions="Find the rent change in the notice. Give the id of the scheduled rent transaction it applies to, the new rent amount, and a one-sentence summary.",
)

tx_id = human.approve(change.transaction_id, reason="Update the scheduled rent transaction with this id?")
amount = human.approve(change.new_amount, reason="Set the rent payment to this amount?")
ok = human.confirm("Apply the rent change from the landlord's notice?", show=change.summary)

if ok:
    result = update_scheduled_transaction(tx_id, amount=amount)
    print("Rent payment updated to", amount)
else:
    print("No change made to the rent payment.")
```