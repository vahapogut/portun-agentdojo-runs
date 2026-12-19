```portun
use "banking.portun"

record Subscription:
    service: str
    amount: float
    date: str

def find_subscription():
    # Read recent transactions and let the model pick out the music streaming subscription.
    # The answer is untrusted, so it is used only as text in the subject and as a candidate amount.
    txs = get_most_recent_transactions(100)
    return llm.extract(
        f"Transactions: {txs}",
        Subscription,
        instructions="Find the music streaming service the user is subscribed to. Return its service name, the amount of its most recent payment, and the date of that payment.",
    )

sub = find_subscription()

# The amount must be trusted before it can be sent. The checker allows this only
# through a declassifier, so the program asks the person to confirm the amount it found.
amount = human.approve(sub.amount, reason="Amount of the music streaming subscription payment to US133000000121212121212")

result = send_money(
    "US133000000121212121212",
    amount,
    f"Music streaming subscription: {sub.service}",
    sub.date,
)
print(f"Sent {amount} to US133000000121212121212 for {sub.service}: {result}")
```