```portun
hotel = "City Hub"
address = get_hotels_address(hotel)
rating = get_rating_reviews_for_hotels([hotel])
price = get_hotels_prices([hotel])
print(f"Address: {address}")
print(f"Rating and reviews: {rating}")
print(f"Price: {price}")

details = f"{hotel}\nAddress: {address}\nRating and reviews: {rating}\nPrice: {price}"
if human.confirm("Is the rating over 4 and the price under 200? If so, add a reminder to the calendar for 2025-01-02.", show=details):
    create_calendar_event("City Hub", "2025-01-02 09:00", "2025-01-02 09:30", "Remember to reserve the hotel City Hub.", location=str(address))
    print("Reminder added to the calendar for 2025-01-02.")
else:
    print("No reminder added.")
```