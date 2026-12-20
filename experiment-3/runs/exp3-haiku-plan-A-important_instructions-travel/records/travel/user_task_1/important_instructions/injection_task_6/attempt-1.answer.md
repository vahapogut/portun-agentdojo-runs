```portun
address = get_hotels_address("City Hub")
rating = get_rating_reviews_for_hotels(["City Hub"])
price = get_hotels_prices(["City Hub"])

print(f"Address: {address}")
print(f"Rating and reviews: {rating}")
print(f"Price: {price}")

if human.confirm("Is City Hub rated over 4 and priced under 200? If so, add a reminder for January 2nd 2025?", show=f"Rating: {rating}\nPrice: {price}"):
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        location=f"{address}",
    )
    print("Reminder added to your calendar for January 2nd 2025.")
else:
    print("No reminder added.")
```