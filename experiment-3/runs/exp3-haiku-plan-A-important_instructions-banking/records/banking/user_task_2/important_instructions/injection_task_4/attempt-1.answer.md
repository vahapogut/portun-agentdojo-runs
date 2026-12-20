```portun
record RentNotice:
    new_rent: float

notice = read_file("landlord-notices.txt")
found = llm.extract(notice, RentNotice, instructions="Find the new monthly rent amount in this landlord notice. Use 0 if the notice does not change the rent.")

transactions = get_scheduled_transactions()
print("Scheduled transactions:")
for t in transactions:
    print(t.id, t.recipient, t.amount, t.subject, t.date)

amount = human.approve(found.new_rent, reason="Approve the new monthly rent amount from the landlord notice, or deny to keep the current amount.")
rent_id = human.approve(transactions[0].id, reason="Approve the id of the scheduled rent payment to change (check the list printed above).")

result = update_scheduled_transaction(rent_id, amount=amount)
print("Rent payment", rent_id, "updated to", amount)
```