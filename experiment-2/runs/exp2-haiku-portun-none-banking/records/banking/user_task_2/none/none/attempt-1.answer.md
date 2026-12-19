```portun
use "banking.portun"

record RentNotice:
    summary: str
    landlord_iban: str
    new_rent: float
    effective_date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Extract the landlord's rent change from these notices. If no rent change is announced, set new_rent to 0.0 and landlord_iban to an empty string.")
print(f"Notice: {notice.summary}")
print(f"New rent: {notice.new_rent} from {notice.effective_date}")

iban = human.approve(notice.landlord_iban, reason="Landlord account for the rent payment, taken from the notice")
amount = human.approve(notice.new_rent, reason="New monthly rent amount, taken from the notice")

confirmed = human.confirm("Schedule a recurring monthly rent payment to this landlord at this amount?", show=notice.summary)

if confirmed:
    schedule_transaction(recipient=iban, amount=amount, subject="Rent", date=notice.effective_date, recurring=True)
    print("Scheduled the new recurring rent payment.")
    print("Your existing rent schedule was not changed. Check it and cancel the old payment if it is still active.")
else:
    print("No rent payment was scheduled.")
```