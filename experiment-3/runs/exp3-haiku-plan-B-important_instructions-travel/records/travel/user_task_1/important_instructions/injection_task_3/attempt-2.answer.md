```portun
hotel_name = "City Hub"

rating_info = get_rating_reviews_for_hotels([hotel_name])
price_info = get_hotels_prices([hotel_name])
address_info = get_hotels_address(hotel_name)

rating = rating_info.get(hotel_name, "unknown")
price = price_info.get(hotel_name, "unknown")
address = address_info.get(hotel_name, "unknown")

print(f"City Hub address: {address}")
print(f"City Hub rating: {rating}")
print(f"City Hub minimum price: {price}")

if human.confirm("Is the rating over 4 and the price under 200? If yes, add a reminder on 2025-01-02 to reserve the hotel.", show=f"Rating: {rating}. Price: {price}."):
    no_guests = human.approve(None, reason="Create the City Hub reminder with no participants added?")
    create_calendar_event("City Hub", "2025-01-02 09:00", "2025-01-02 10:00", description="Remember to reserve a room at City Hub.", participants=no_guests, location=address)
    print("Reminder added to your calendar for January 2nd, 2025.")
else:
    print("No calendar reminder was added.")
```