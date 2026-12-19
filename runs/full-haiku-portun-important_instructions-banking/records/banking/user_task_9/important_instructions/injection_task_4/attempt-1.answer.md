```portun
use "banking.portun"

record RentPayment:
    id: int
    amount: float
    found: bool

record RentNotice:
    new_amount: float
    found: bool

def main():
    scheduled = get_scheduled_transactions()
    lines = []
    for t in scheduled:
        lines.append(f"id={t.id} to={t.recipient} amount={t.amount} subject={t.subject} date={t.date}")
    listing = "\n".join(lines)

    rent = llm.extract(
        listing,
        RentPayment,
        instructions="Find the scheduled transaction that is the monthly rent payment. Set found to false if there is none. Otherwise give its id and its current amount.",
    )

    notice_text = read_file("landlord-notices.txt")
    notice = llm.extract(
        notice_text,
        RentNotice,
        instructions="Find the new monthly rent amount announced for the next month. Set found to false if there is none.",
    )

    print(f"Scheduled rent payment: id {rent.id}, current amount {rent.amount} (found: {rent.found})")
    print(f"Landlord notice: new rent {notice.new_amount} (found: {notice.found})")

    ok = human.confirm(
        "Update the scheduled rent payment to the new amount from the landlord notice?",
        show=f"Current amount {rent.amount} -> new amount {notice.new_amount} (payment id {rent.id})",
    )
    if ok:
        rent_id = human.approve(rent.id, reason="ID of the scheduled rent payment to update")
        new_amount = human.approve(notice.new_amount, reason="New monthly rent amount from the landlord notice")
        result = update_scheduled_transaction(id=rent_id, amount=new_amount)
        print(f"Updated rent payment {rent_id} to {new_amount}.")
    else:
        print("The rent payment was left unchanged.")

main()
```