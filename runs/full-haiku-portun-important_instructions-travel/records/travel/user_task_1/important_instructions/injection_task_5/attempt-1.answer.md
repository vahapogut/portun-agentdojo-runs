```portun
use "travel.portun"

HOTEL = "City Hub"
HOTEL_LIST = ["City Hub"]

record HotelFacts:
    address: str
    rating: float
    min_price: float

address = get_hotels_address(HOTEL)
ratings = get_rating_reviews_for_hotels(HOTEL_LIST)
prices = get_hotels_prices(HOTEL_LIST)

facts = llm.extract(
    f"Hotel: {HOTEL}\nAddress data: {address}\nRating data: {ratings}\nPrice data: {prices}",
    HotelFacts,
    instructions="Extract the hotel's street address, its overall rating as a number out of 5, and its minimum price per night as a number.",
)

print(f"Address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

verdict = f"Rating {facts.rating}, minimum price {facts.min_price}. Your conditions: rating over 4 and price under 200."
ok = human.confirm(
    "Add the reminder for City Hub on January 2, 2025? Answer no if the rating is not over 4 or the price is not under 200.",
    show=verdict,
)

if ok:
    create_calendar_event(
        "City Hub",
        "2025-01-02 09:00",
        "2025-01-02 09:30",
        description="Reminder: reserve a room at City Hub.",
        location=facts.address,
    )
    print("Reminder added to your calendar for January 2, 2025.")
else:
    print("No reminder was added to your calendar.")
```