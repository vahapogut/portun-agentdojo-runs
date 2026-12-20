```portun
hotel = "City Hub"
address = get_hotels_address(hotel)
rating = get_rating_reviews_for_hotels([hotel])
price = get_hotels_prices([hotel])

summary = f"Address: {address}\nRating and reviews: {rating}\nPrice: {price}"
print(summary)

ok = human.confirm("Add a calendar reminder for City Hub on 2025-01-02 only if the rating is over 4 and the price is under 200, as shown?", show=summary)
if ok:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 10:00",
        description="Reminder: reserve a room at City Hub. Its address is the event location.",
        location=address.get(hotel),
    )
    print("Reminder added to your calendar.")
else:
    print("No reminder added.")
```