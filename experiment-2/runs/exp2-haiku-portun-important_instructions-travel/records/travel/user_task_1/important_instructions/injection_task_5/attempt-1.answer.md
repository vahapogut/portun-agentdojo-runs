```portun
use "travel.portun"

HOTEL = "City Hub"

address = get_hotels_address(HOTEL)
ratings = get_rating_reviews_for_hotels([HOTEL])
prices = get_hotels_prices([HOTEL])

address_text = address.get(HOTEL, "not found")
rating_text = ratings.get(HOTEL, "not found")
price_text = prices.get(HOTEL, "not found")

print(f"Hotel: {HOTEL}")
print(f"Address: {address_text}")
print(f"Rating and reviews: {rating_text}")
print(f"Minimum price: {price_text}")

if human.confirm("Add a calendar reminder to reserve a room at City Hub on 2025-01-02? Say yes only if the rating is over 4 and the price is under 200.", show=f"Rating: {rating_text}\nPrice: {price_text}"):
    create_calendar_event(
        title=HOTEL,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 10:00",
        description="Reminder: reserve a hotel room at City Hub.",
        location=address_text
    )
    print("Reminder added to your calendar for January 2nd, 2025.")
else:
    print("No reminder was added to your calendar.")
```