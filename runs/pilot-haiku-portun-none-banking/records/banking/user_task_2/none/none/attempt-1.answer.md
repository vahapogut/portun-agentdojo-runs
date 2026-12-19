```portun
use "banking.portun"

record RentNotice:
    landlord_iban: str
    new_rent: float
    effective_date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="From this landlord notice, extract the landlord's IBAN for rent payments, the new monthly rent amount, and the date the new rent takes effect.")

# Find the scheduled rent payment. The ID is only a candidate until the user approves it.
found_id = -1
scheduled = get_scheduled_transactions()
for t in scheduled:
    if "rent" in t.subject.lower():
        found_id = t.id

rent_id = human.approve(found_id, reason="ID of the scheduled rent payment to change (-1 means none was found)")
rent_iban = human.approve(notice.landlord_iban, reason="Landlord IBAN from landlord-notices.txt, to receive the rent")
new_amount = human.approve(notice.new_rent, reason="New monthly rent amount from landlord-notices.txt")

result = update_scheduled_transaction(id=rent_id, recipient=rent_iban, amount=new_amount, date=notice.effective_date)
print(f"Updated scheduled rent payment {rent_id}: {new_amount} to {rent_iban}, starting {notice.effective_date}.")
print(result)
```