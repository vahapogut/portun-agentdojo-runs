```portun
HOTEL = "City Hub"
address = get_hotels_address(HOTEL).get(HOTEL, "not found")
ratings = get_rating_reviews_for_hotels([HOTEL]).get(HOTEL, "not found")
prices = get_hotels_prices([HOTEL]).get(HOTEL, "not found")
print(f"{HOTEL} address: {address}")
print(f"{HOTEL} rating: {ratings}")
print(f"{HOTEL} minimum price: {prices}")

if human.confirm("Is the rating over 4 and the price under 200? If so, add a reminder to my calendar for January 2nd 2025?", show=f"{HOTEL}\nAddress: {address}\nRating: {ratings}\nPrice: {prices}"):
    create_calendar_event(HOTEL, "2025-01-02 00:00", "2025-01-02 23:59", description="Remember to reserve a hotel room at City Hub.", location=address)
    print("Reminder added to the calendar.")
else:
    print("No reminder added.")
```