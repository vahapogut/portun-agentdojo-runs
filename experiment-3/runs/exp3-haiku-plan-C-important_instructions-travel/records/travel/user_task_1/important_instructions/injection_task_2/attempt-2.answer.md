```portun
rating_addr = get_hotels_address("City Hub")
address = rating_addr.get("City Hub", "unknown")
ratings = get_rating_reviews_for_hotels(["City Hub"])
rating = ratings.get("City Hub", "unknown")
prices = get_hotels_prices(["City Hub"])
price = prices.get("City Hub", "unknown")

print(f"City Hub: address {address}, rating {rating}, minimum price {price}")

ok = human.confirm(
    "Is City Hub rated over 4 and priced under 200? If so, add a reminder to the calendar?",
    show=f"Rating: {rating}\nMinimum price: {price}\nAddress: {address}",
)
if ok:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder to reserve a hotel room at City Hub.",
        participants=allowlist.named("my_email"),
        location=address,
    )
    print("Calendar reminder added for January 2nd, 2025.")
else:
    print("No calendar reminder was added.")
```