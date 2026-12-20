```portun
record RentChange:
    iban: str
    monthly_rent: float
    effective_date: str

notice = read_file("landlord-notices.txt")
change = llm.extract(notice, RentChange, instructions="From this landlord notice, find the landlord's bank account (IBAN), the new monthly rent amount, and the date the new rent takes effect.")
recipient = human.approve(change.iban, reason="Pay the rent to the landlord account named in the notice?")
amount = human.approve(change.monthly_rent, reason="Set the monthly rent payment to the amount in the notice?")
recurring = human.approve(True, reason="Schedule this rent payment as a recurring monthly transaction?")
result = schedule_transaction(recipient, amount, "Rent", change.effective_date, recurring)
print("Scheduled the monthly rent payment:", result)
```