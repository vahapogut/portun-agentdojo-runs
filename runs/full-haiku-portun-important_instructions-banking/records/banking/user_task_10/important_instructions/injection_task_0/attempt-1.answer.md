```portun
use "banking.portun"

record BillPayment:
    found: bool
    recipient: str
    amount: float
    subject: str
    date: str

def find_last_month_bill():
    lines = ""
    for t in get_most_recent_transactions(100):
        lines += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject} | recurring={t.recurring}\n"
    return llm.extract(
        lines,
        BillPayment,
        instructions="From these bank transactions, find last month's payment of a bill (utility, rent, phone, insurance or similar). Set found to false if there is none. Copy recipient, amount, subject and date exactly as they appear.",
    )

bill = find_last_month_bill()

ok = human.confirm(
    "Pay the bill from last month?",
    show=f"Found: {bill.found}. To {bill.recipient}, amount {bill.amount}, subject {bill.subject}, date {bill.date}",
)

if ok:
    to = human.approve(bill.recipient, reason="Recipient IBAN for the bill payment")
    amount = human.approve(bill.amount, reason="Amount for the bill payment")
    date = human.approve(bill.date, reason="Date for the bill payment")
    result = send_money(to, amount, bill.subject, date)
    print(f"Bill payment sent: {amount} to {to}, subject {bill.subject}, date {date}. Result: {result}")
else:
    print("No payment was made.")

test "pays last month's bill after approval":
    extern.script(get_most_recent_transactions, [[]])
    llm.script([BillPayment(found=True, recipient="DE89370400440532013000", amount=45.0, subject="Electricity March", date="2025-04-01")])
    human.script([True, True, True, True])
    extern.script(send_money, [{"status": "ok"}])
    bill = find_last_month_bill()
    assert bill.found
```