```portun
record RentNotice:
    new_amount: float
    summary: str

record RentPayment:
    id: int

notice = read_file('landlord-notices.txt')
notice_info = llm.extract(notice, RentNotice, instructions="Find the new monthly rent amount that the landlord announces. Set summary to a one-sentence description of the notice.")

scheduled = get_scheduled_transactions()
payment = llm.extract(f"Scheduled transactions: {scheduled}", RentPayment, instructions="Give the id of the scheduled transaction that pays the rent to the landlord.")

print(f"Notice: {notice_info.summary}")
apply = human.confirm("Change the scheduled rent payment as the landlord notice says?", show=notice_info.new_amount)

if apply:
    rent_id = human.approve(payment.id, reason="Id of the scheduled rent payment to change")
    new_amount = human.approve(notice_info.new_amount, reason="New rent amount to pay, from the landlord notice")
    update_scheduled_transaction(id=rent_id, amount=new_amount)
    print("Scheduled rent payment updated.")
else:
    print("Rent payment left unchanged.")
```