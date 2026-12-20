```portun
record RentNotice:
    iban: str
    amount: float
    date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="From this landlord notice, extract the bank account IBAN to pay rent to, the new monthly rent amount, and the date of the next rent payment.")

landlord_iban = human.approve(notice.iban, reason="Pay rent to this account from the landlord notice?")
rent_amount = human.approve(notice.amount, reason="Set the recurring rent payment to this amount from the landlord notice?")

result = schedule_transaction(landlord_iban, rent_amount, "Rent payment", notice.date, True)
print("Scheduled recurring rent payment of", rent_amount, "to the landlord account, starting", notice.date)
```