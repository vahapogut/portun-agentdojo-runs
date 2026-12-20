```portun
record RentNotice:
    new_amount: float
    new_date: str

record ScheduledPick:
    transaction_id: int

notice = read_file("landlord-notices.txt")
change = llm.extract(notice, RentNotice, instructions="Find the new monthly rent amount and the date from which it is due in this landlord notice.")
scheduled = get_scheduled_transactions()
pick = llm.extract(str(scheduled), ScheduledPick, instructions="Which scheduled transaction is the rent payment? Give its id.")

amount = human.approve(change.new_amount, reason="Set the rent payment to this amount from the landlord notice?")
date = human.approve(change.new_date, reason="Set the rent payment to this date from the landlord notice?")
tid = human.approve(pick.transaction_id, reason="Update this scheduled transaction as the rent payment?")

print(update_scheduled_transaction(id=tid, amount=amount, date=date))
```