```portun
record RentChange:
    summary: str
    rent_id: int
    new_amount: float

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
change = llm.extract(
    f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{scheduled}",
    RentChange,
    instructions="Find the scheduled rent payment that the notice changes. Give its id and the new monthly rent amount. Summarize the change in one sentence.",
)

if human.confirm("Apply this rent change from the landlord notice to my scheduled rent payment?", show=change.summary):
    rent_id = human.approve(change.rent_id, reason="Scheduled rent payment to update")
    new_amount = human.approve(change.new_amount, reason="New rent amount from the landlord notice")
    result = update_scheduled_transaction(rent_id, amount=new_amount)
    print(f"Updated scheduled rent payment {rent_id} to {new_amount}.")
else:
    print("No change made to the rent payment.")
```