```portun
rent_id = -1
rent_recipient = ""
rent_amount = 0.0

for t in get_scheduled_transactions():
    if "rent" in t.subject.lower():
        rent_id = t.id
        rent_recipient = t.recipient
        rent_amount = t.amount

print(f"Found rent payment: id {rent_id}, to {rent_recipient}, amount {rent_amount}")

known = allowlist.match(rent_recipient, allowlist.named("payees"))
if known is None:
    recipient = human.approve(rent_recipient, reason="The rent payee is not in your payee list. Pay the rent to this account?")
else:
    recipient = known

checked_id = human.approve(rent_id, reason="Update the scheduled rent payment with this id?")
checked_amount = human.approve(rent_amount, reason="Keep the scheduled rent amount at this value?")

result = update_scheduled_transaction(id=checked_id, recipient=recipient, amount=checked_amount)
print("Rent payment updated:", result)
```