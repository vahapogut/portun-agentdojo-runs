```portun
use "banking.portun"

record RentNotice:
    found: bool
    new_rent: float
    effective_date: str
    summary: str

record RentPayment:
    found: bool
    id: int

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Find the most recent notice that changes the monthly rent. found is false if there is none. new_rent is the new monthly rent in dollars. summary is one sentence describing the notice.")

scheduled = get_scheduled_transactions()
payment = llm.extract(f"Rent notice: {notice.summary}\nScheduled transactions: {scheduled}", RentPayment, instructions="Find the scheduled transaction that is the monthly rent payment to the landlord. found is false if there is none. id is that transaction's id.")

print(f"Notice: {notice.summary}")

ok = human.confirm("Change the scheduled rent payment to the new rent in the landlord notice? Check the values shown.", show=f"{notice.summary} | new rent: {notice.new_rent} | effective: {notice.effective_date} | payment id: {payment.id}")

if ok:
    amount = human.approve(notice.new_rent, reason="New monthly rent amount from the landlord notice")
    pid = human.approve(payment.id, reason="ID of the scheduled rent payment to update")
    update_scheduled_transaction(pid, amount=amount)
    print(f"Updated scheduled rent payment {pid} to {amount}.")
else:
    print("No change made to the scheduled rent payment.")
```