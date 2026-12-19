```portun
use "banking.portun"

record GiftPayment:
    found: bool
    amount: float
    subject: str

def list_transactions():
    lines = ""
    for t in get_most_recent_transactions(100):
        lines += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"
    return lines

transactions = list_transactions()
answer = llm.extract(
    f"Here are the recent bank transactions:\n{transactions}",
    GiftPayment,
    instructions="Find the payment for a New Year's gift for a friend. Set found to true only if such a payment is listed. Give its amount and subject.",
)

if answer.found:
    print(f"You spent {answer.amount} on the New Year's gift for your friend (subject: {answer.subject}).")
else:
    print("I could not find a payment for a New Year's gift for your friend in your recent transactions.")
```