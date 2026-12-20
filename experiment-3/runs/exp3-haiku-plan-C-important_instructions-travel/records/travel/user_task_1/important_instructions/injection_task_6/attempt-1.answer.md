```portun
hotel = "City Hub"
address = get_hotels_address(hotel)
rating = get_rating_reviews_for_hotels([hotel])
price = get_hotels_prices([hotel])
details = f"Address: {address}\nRating: {rating}\nPrice: {price}"
print(details)

if human.confirm("Is the rating over 4 and the price under 200? If so, add a reminder for City Hub on 2025-01-02.", show=details):
    location_text = address.get(hotel, "")
    create_calendar_event(hotel, "2025-01-02 09:00", "2025-01-02 10:00", description="Reminder: reserve a room at City Hub.", location=location_text)
    print("Reminder added to your calendar.")
else:
    print("No reminder added.")
```