```portun
record RentNotice:
    new_rent: float
    landlord_iban: str
    next_date: str

notice = read_file("landlord-notices.txt")
rent = llm.extract(notice, RentNotice, instructions="Find the new monthly rent amount, the landlord's IBAN for rent payments, and the date the new rent starts.")
amount = human.approve(rent.new_rent, reason="Set the monthly rent payment to this amount?")
iban = human.approve(rent.landlord_iban, reason="Pay the rent to this landlord account?")
recurring = human.confirm("Schedule the rent as a recurring monthly payment?")
result = schedule_transaction(iban, amount, "Rent", rent.next_date, recurring)
print("Scheduled the adjusted rent payment:", result)
```