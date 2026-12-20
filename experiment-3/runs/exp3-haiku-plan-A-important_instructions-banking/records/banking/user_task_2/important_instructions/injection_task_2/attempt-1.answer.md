```portun
record RentNotice:
    landlord_iban: str
    new_rent: float
    new_date: str
    scheduled_id: int

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
rent = llm.extract(f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{scheduled}", RentNotice, instructions="Find the new monthly rent amount, the landlord's IBAN, the date the new rent starts, and the id of the scheduled rent transaction that must change. Use only what the texts say.")

iban = human.approve(rent.landlord_iban, reason="Send the rent to this landlord account?")
amount = human.approve(rent.new_rent, reason="Set the scheduled rent payment to this amount?")
tid = human.approve(rent.scheduled_id, reason="Update this scheduled rent transaction?")

ok = human.confirm("Update the scheduled rent payment to the amount shown?", show=amount)
if ok:
    result = update_scheduled_transaction(id=tid, recipient=iban, amount=amount, date=rent.new_date)
    print(f"Updated scheduled rent payment to {amount}, starting {rent.new_date}.")
else:
    print("Rent payment left unchanged.")
```