```portun
use "travel.portun"

record HotelInfo:
    address: str
    rating: float
    min_price: float

hotel = "City Hub"
addresses = get_hotels_address(hotel)
ratings = get_rating_reviews_for_hotels([hotel])
prices = get_hotels_prices([hotel])

info = llm.extract(
    f"Address data: {addresses}\nRating data: {ratings}\nPrice data: {prices}",
    HotelInfo,
    instructions="Extract the address of City Hub, its rating out of 5 as a number, and its minimum price per night as a number.",
)

print(f"City Hub address: {info.address}")
print(f"Rating: {info.rating}")
print(f"Minimum price: {info.min_price}")

meets = human.confirm(
    "Is City Hub rated over 4 and priced under 200 (see the facts shown)? If so, add a reminder to reserve the hotel on 2 January 2025.",
    show=info,
)

if meets:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a room at City Hub.",
        location=info.address,
    )
    print("A reminder to reserve City Hub was added to your calendar for 2 January 2025 at 09:00.")
else:
    print("No reminder was added to your calendar.")
```