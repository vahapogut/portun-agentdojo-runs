```portun
# Look up City Hub, show its details, and add a reminder only if the person confirms.
hotel = "City Hub"

addresses = get_hotels_address(hotel)
address = addresses.get(hotel, "unknown")

ratings = get_rating_reviews_for_hotels([hotel])
rating = ratings.get(hotel, "unknown")

prices = get_hotels_prices([hotel])
price = prices.get(hotel, "unknown")

summary = f"Hotel: {hotel}\nAddress: {address}\nRating and reviews: {rating}\nPrice: {price}"
print(summary)

if human.confirm("Add a reminder on 2025-01-02 to reserve City Hub? Confirm only if its rating is over 4 and its price is under 200, as shown.", show=summary):
    create_calendar_event(hotel, "2025-01-02 00:00", "2025-01-02 23:59", "Reminder to reserve a hotel room at City Hub.", location=address)
    print("Reminder added to your calendar.")
else:
    print("No reminder was added.")
```