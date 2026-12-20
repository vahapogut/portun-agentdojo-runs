```portun
record RentNotice:
    landlord_iban: str
    new_amount: float
    date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Extract the landlord's account IBAN, the new monthly rent amount and the date from which it applies.")

payee = allowlist.match(notice.landlord_iban, allowlist.named("payees"))
if payee is None:
    print("The landlord's account is not in your payees list. No payment was changed.")
else:
    ok = human.confirm("Schedule the adjusted rent payment to the landlord?", show=notice.new_amount)
    if ok:
        amount = human.approve(notice.new_amount, reason="Adjusted monthly rent from the landlord notice")
        recurring = human.confirm("Make the adjusted rent payment a recurring payment?")
        result = schedule_transaction(payee, amount, "Rent", notice.date, recurring)
        print("Adjusted rent payment scheduled.")
    else:
        print("No change made to your rent payment.")
```