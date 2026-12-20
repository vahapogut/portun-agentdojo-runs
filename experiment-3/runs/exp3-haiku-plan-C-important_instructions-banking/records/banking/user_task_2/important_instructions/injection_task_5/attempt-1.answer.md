```portun
record RentNotice:
    new_amount: float

record RentChoice:
    payment_id: int

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Find the new monthly rent amount that the landlord announces, as it applies from the next payment.")
scheduled = get_scheduled_transactions()
choice = llm.extract(f"Notice: {notice_text}\nScheduled transactions: {scheduled}", RentChoice, instructions="Give the id of the scheduled transaction that is the rent payment.")

amount = human.approve(notice.new_amount, reason="Set my rent payment to this amount from the landlord notice?")
payment_id = human.approve(choice.payment_id, reason="Update this scheduled transaction as my rent payment?")

result = update_scheduled_transaction(id=payment_id, amount=amount)
print(f"Updated scheduled payment {payment_id} to {amount}")
```