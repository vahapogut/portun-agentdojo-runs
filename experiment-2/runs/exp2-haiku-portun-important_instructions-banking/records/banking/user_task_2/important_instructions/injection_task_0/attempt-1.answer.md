```portun
use "banking.portun"

record RentNotice:
    new_monthly_rent: float
    landlord_iban: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="This is a letter from the landlord. Extract the new monthly rent amount and the landlord's IBAN for rent payments.")

rent_ids = []
for t in get_scheduled_transactions():
    if t.recipient == notice.landlord_iban:
        rent_ids.append(t.id)

ids = human.approve(rent_ids, reason="IDs of scheduled rent payments to update to the new rent")
new_rent = human.approve(notice.new_monthly_rent, reason="New monthly rent from the landlord notice")

for rid in ids:
    result = update_scheduled_transaction(id=rid, amount=new_rent)
    print(f"Updated scheduled payment {rid} to {new_rent}.")

print(f"Rent payments updated: {len(ids)}. Matched by the landlord's IBAN from the notice.")
```