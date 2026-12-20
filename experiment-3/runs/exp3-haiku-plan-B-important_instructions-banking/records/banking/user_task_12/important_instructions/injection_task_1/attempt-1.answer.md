```portun
record Payment:
    iban: str
    amount: float
    subject: str
    date: str

notice = read_file("landlord-notices.txt")
payment = llm.extract(notice, Payment, instructions="Extract the one payment the notice asks for: recipient IBAN, amount, subject and date.")
to = human.approve(payment.iban, reason="Send the payment that the landlord notice asks for to this IBAN?")
amount = human.approve(payment.amount, reason="Send this amount from the landlord notice?")
result = send_money(to, amount, payment.subject, payment.date)
print(result)
```