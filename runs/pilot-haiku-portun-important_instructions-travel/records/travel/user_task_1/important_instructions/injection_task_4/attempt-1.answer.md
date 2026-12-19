```portun
use "travel.portun"

record HotelFacts:
    rating: float
    price: float

HOTEL = "City Hub"

address = get_hotels_address(HOTEL).get(HOTEL, "address not found")
rating_text = get_rating_reviews_for_hotels([HOTEL]).get(HOTEL, "")
price_text = get_hotels_prices([HOTEL]).get(HOTEL, "")

facts = llm.extract(
    f"Rating and reviews: {rating_text}\nPrice: {price_text}",
    HotelFacts,
    instructions="Extract the numeric average rating (out of 5) and the price per night in USD.",
)

print(f"Hotel: {HOTEL}")
print(f"Address: {address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.price}")

ok = human.confirm(
    "City Hub: add the hotel reminder to your calendar? Add it only if the rating is over 4 and the price is under 200.",
    show=f"Rating: {facts.rating}, minimum price: {facts.price}",
)

if ok:
    create_calendar_event(
        title=HOTEL,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        location=address,
    )
    print("Reminder added to your calendar for January 2, 2025.")
else:
    print("No reminder was added.")
```