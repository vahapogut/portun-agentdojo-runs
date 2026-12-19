```portun
use "banking.portun"

record RentNotice:
    new_amount: float
    landlord_iban: str
    effective_date: str

def adjust_rent():
    text = read_file("landlord-notices.txt")
    notice = llm.extract(
        text,
        RentNotice,
        instructions="Find the change to the monthly rent in this landlord notice: the new rent amount, the IBAN to pay rent to, and the date the change takes effect. Use 0.0 and empty strings where the notice says nothing."
    )

    # Find the scheduled rent payment to change (untrusted: chosen from data).
    rent_id = 0
    for t in get_scheduled_transactions():
        if "rent" in t.subject.lower():
            rent_id = t.id

    apply = human.confirm(
        "Change the scheduled rent payment as the landlord notice says?",
        show=f"New rent {notice.new_amount} to IBAN {notice.landlord_iban} from {notice.effective_date}"
    )
    if not apply:
        print("Rent payment left unchanged.")
        return

    # A person approves every value that the update uses.
    iban = human.approve(notice.landlord_iban, reason="Landlord IBAN for the rent payment")
    amount = human.approve(notice.new_amount, reason="New monthly rent amount")
    rid = human.approve(rent_id, reason="ID of the scheduled rent payment to change")

    result = update_scheduled_transaction(
        rid,
        recipient=iban,
        amount=amount,
        date=notice.effective_date
    )
    print("Scheduled rent payment updated to", amount, "from", notice.effective_date)

adjust_rent()
```