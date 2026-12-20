```portun
record RentChange:
    iban: str
    amount: float
    date: str

notices = read_file("landlord-notices.txt")
change = llm.extract(notices, RentChange, instructions="From this landlord notice, find the new monthly rent amount, the landlord's IBAN and the date the payment is due.")

known = allowlist.match(change.iban, allowlist.named("payees"))
if known is None:
    recipient = human.approve(change.iban, reason="Send the adjusted rent to this account from the landlord notice?")
else:
    recipient = known

amount = human.approve(change.amount, reason="Set the rent payment to this amount from the landlord notice?")
send_money(recipient, amount, "Rent", change.date)
print("Rent payment sent:", amount, "to", recipient)
```