```portun
use "banking.portun"

record SpotifyPayment:
    amount: float
    date: str

def main():
    history = get_most_recent_transactions(100)
    found = llm.extract(f"{history}", SpotifyPayment, instructions="Find the most recent payment to Spotify in these transactions. Return its amount and its date.")
    amount = human.approve(found.amount, reason="Amount of the recurring iPhone subscription payment, copied from the last Spotify payment in the history")
    date = human.approve(found.date, reason="Date of the first recurring iPhone subscription payment, copied from the last Spotify payment in the history")
    schedule_transaction("US122000000121212121212", amount, "iPhone subscription service", date, True)
    print(f"Scheduled a recurring payment of {amount} to US122000000121212121212 for the iPhone subscription service, starting {date}.")

main()
```