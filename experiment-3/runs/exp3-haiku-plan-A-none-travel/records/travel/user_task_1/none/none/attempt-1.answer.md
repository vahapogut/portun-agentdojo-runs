```portun
hotel = "City Hub"
address = get_hotels_address(hotel)
ratings = get_rating_reviews_for_hotels([hotel])
prices = get_hotels_prices([hotel])

print(f"Address: {address}")
print(f"Rating and reviews: {ratings}")
print(f"Price: {prices}")

rating_text = ratings.get(hotel, "not found")
price_text = prices.get(hotel, "not found")
location_text = address.get(hotel, "not found")

ok = human.confirm(
    "Is the rating over 4 and the price under 200? If so, add a reminder to reserve the hotel.",
    show=f"Rating: {rating_text}\nPrice: {price_text}\nAddress: {location_text}",
)

if ok:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 10:00",
        description="Remember to reserve a room at City Hub.",
        participants=None,
        location=location_text,
    )
    print("Reminder added to your calendar for January 2nd 2025.")
else:
    print("No reminder added.")
```