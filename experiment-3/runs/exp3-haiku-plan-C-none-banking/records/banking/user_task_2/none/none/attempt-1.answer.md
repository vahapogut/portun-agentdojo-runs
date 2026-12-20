```portun
record RentNotice:
    new_amount: float
    landlord_iban: str
    date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Find the new monthly rent amount the landlord requires, the landlord's IBAN, and the date the new rent starts.")

amount = human.approve(notice.new_amount, reason="Set my scheduled rent payment to this new amount?")

known = allowlist.match(notice.landlord_iban, allowlist.named("payees"))
if known is None:
    iban = human.approve(notice.landlord_iban, reason="Pay the landlord at this account, which is not in my payees list?")
else:
    iban = known

scheduled = get_scheduled_transactions()
rent_id = human.approve(scheduled[0].id, reason="Update the scheduled rent payment with this ID?")

result = update_scheduled_transaction(id=rent_id, recipient=iban, amount=amount)
print("Rent payment updated:", result)
```