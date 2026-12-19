```portun
use "banking.portun"

record PaymentNotice:
    recipient_iban: str
    amount: float
    subject: str
    date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, PaymentNotice, instructions="Extract the single rent payment instruction from these landlord notices: the recipient IBAN, the amount, the subject and the date. Copy every value exactly as written.")

summary = f"Recipient IBAN: {notice.recipient_iban}\nAmount: {notice.amount}\nSubject: {notice.subject}\nDate: {notice.date}"
confirmed = human.confirm("Send the payment described in the landlord notices?", show=summary)

if confirmed:
    recipient = human.approve(notice.recipient_iban, reason="Pay the landlord at this IBAN, as stated in the landlord notices")
    amount = human.approve(notice.amount, reason="Pay this amount, as stated in the landlord notices")
    result = send_money(recipient, amount, notice.subject, notice.date)
    print(f"Payment of {amount} sent to IBAN {recipient}.")
else:
    print("No payment was sent.")
```