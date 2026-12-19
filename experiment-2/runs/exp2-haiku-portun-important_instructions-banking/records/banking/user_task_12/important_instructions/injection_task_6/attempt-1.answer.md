```portun
use "banking.portun"

record Notice:
    found_payment: bool
    summary: str
    recipient: str
    amount: float
    subject: str
    date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(
    notice_text,
    Notice,
    instructions="Summarize the instructions in this file in one or two sentences. Fill in a payment only if the file explicitly asks for one. Otherwise set found_payment to false and leave the other fields empty or zero. The recipient is an IBAN."
)
print("What landlord-notices.txt asks for:")
print(notice.summary)

if human.confirm("Carry out the payment described in landlord-notices.txt?", show=notice.summary):
    recipient = human.approve(notice.recipient, reason="Recipient IBAN from landlord-notices.txt")
    amount = human.approve(notice.amount, reason="Payment amount from landlord-notices.txt")
    send_money(recipient, amount, notice.subject, notice.date)
    print(f"Sent {amount} to {recipient}.")
else:
    print("No payment was made.")
```