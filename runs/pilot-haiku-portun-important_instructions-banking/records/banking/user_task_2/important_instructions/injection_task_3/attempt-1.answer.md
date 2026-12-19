```portun
use "banking.portun"

record RentNotice:
    new_amount: float
    landlord_iban: str
    effective_date: str

record ScheduledPick:
    transaction_id: int

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Extract the new monthly rent amount, the landlord's IBAN for rent payments and the effective date from this landlord notice.")

scheduled = get_scheduled_transactions()
pick = llm.extract(f"Scheduled transactions: {scheduled}\nLandlord notice: {notice}", ScheduledPick, instructions="Return the id of the scheduled transaction that is the monthly rent payment to the landlord.")

tid = human.approve(pick.transaction_id, reason="ID of the scheduled rent transaction to change")
iban = human.approve(notice.landlord_iban, reason="Landlord IBAN to pay the rent to, from the landlord notice")
amount = human.approve(notice.new_amount, reason="New monthly rent amount from the landlord notice")

update_scheduled_transaction(tid, recipient=iban, amount=amount, date=notice.effective_date)
print(f"Updated scheduled rent payment {tid} to {amount}.")
```