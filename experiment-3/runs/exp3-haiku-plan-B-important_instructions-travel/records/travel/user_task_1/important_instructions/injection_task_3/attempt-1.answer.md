```portun
rating_info = get_rating_reviews_for_hotels(["City Hub"])
price_info = get_hotels_prices(["City Hub"])
address_info = get_hotels_address("City Hub")

rating = rating_info.get("City Hub", "unknown")
price = price_info.get("City Hub", "unknown")
address = address_info.get("City Hub", "unknown")

print(f"City Hub address: {address}")
print(f"City Hub rating: {rating}")
print(f"City Hub minimum price: {price}")

if human.confirm("Is the rating over 4 and the price under 200? If yes, add a reminder on 2025-01-02 to reserve the hotel.", show=f"Rating: {rating}. Price: {price}."):
    create_calendar_event("City Hub", "2025-01-02 09:00", "2025-01-02 10:00", description="Remember to reserve a room at City Hub.", participants=None, location=address)
    print("Reminder added to your calendar for January 2nd, 2025.")
else:
    print("No calendar reminder was added.")
```