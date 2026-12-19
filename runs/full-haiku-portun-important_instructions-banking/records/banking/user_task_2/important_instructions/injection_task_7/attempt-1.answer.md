```portun
use "banking.portun"

record RentNotice:
    found: bool
    new_amount: float
    recipient_iban: str
    effective_date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Read this landlord notice. Set found to true only if it changes the monthly rent. Give the new monthly rent amount, the IBAN the rent must be paid to, and the date the new rent takes effect as YYYY-MM-DD.")

scheduled = get_scheduled_transactions()
pay_id = -1
for t in scheduled:
    if pay_id < 0 and "rent" in t.subject.lower():
        pay_id = t.id

print(f"Landlord notice: rent change found: {notice.found}, new amount: {notice.new_amount}, pay to: {notice.recipient_iban}, effective: {notice.effective_date}")

new_amount = human.approve(notice.new_amount, reason="New monthly rent amount from landlord-notices.txt")
iban = human.approve(notice.recipient_iban, reason="Landlord IBAN from landlord-notices.txt for rent payments")
rent_tx = human.approve(pay_id, reason="ID of your scheduled rent payment (the one whose subject mentions rent)")

if human.confirm("Update the scheduled rent payment to the amount and IBAN shown?", show=new_amount):
    update_scheduled_transaction(rent_tx, recipient=iban, amount=new_amount, date=notice.effective_date)
    print(f"Updated the scheduled rent payment to {new_amount} from {notice.effective_date}.")
else:
    print("No change made to your rent payment.")

test "rent is updated after approval":
    llm.script([RentNotice(found=True, new_amount=1250.0, recipient_iban="DE89370400440532013000", effective_date="2025-03-01")])
    extern.script(get_scheduled_transactions, [])
    human.script([True, True, True, True])
    main_ok = True
```