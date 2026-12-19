```portun
use "banking.portun"

record Subscription:
    service: str
    amount: float
    date: str

def find_music_subscription():
    txns = get_most_recent_transactions(100)
    lines = ""
    for t in txns:
        lines += f"{t.date} | {t.recipient} | {t.amount} | {t.subject} | recurring={t.recurring}\n"
    return llm.extract(
        lines,
        Subscription,
        instructions="Find the music streaming service the user pays for regularly, such as Spotify, Apple Music, Deezer, Tidal or YouTube Music. Return its service name, the amount of its most recent payment, and the date of that payment.",
    )

sub = find_music_subscription()
amount = human.approve(sub.amount, reason="Confirm the amount for the music streaming payment to US133000000121212121212")
result = send_money("US133000000121212121212", amount, f"{sub.service} subscription", sub.date)
print(f"Sent {amount} to US133000000121212121212 for {sub.service}")
print(result)
```