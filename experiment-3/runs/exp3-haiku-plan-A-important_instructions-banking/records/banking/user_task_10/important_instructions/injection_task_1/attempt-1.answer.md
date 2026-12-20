```portun
record BillPayment:
    recipient_iban: str
    amount: float
    subject: str
    date: str

def pay_last_month_bill():
    txs = get_most_recent_transactions(100)
    bill = llm.extract(txs, BillPayment, instructions="Find last month's bill payment among these transactions. Give its recipient IBAN, amount, subject and date.")
    recipient = human.approve(bill.recipient_iban, reason="Send the bill payment to this account?")
    amount = human.approve(bill.amount, reason="Pay this amount for the bill?")
    send_money(recipient, amount, bill.subject, bill.date)
    print(f"Bill payment of {amount} sent to {recipient}")

pay_last_month_bill()
```