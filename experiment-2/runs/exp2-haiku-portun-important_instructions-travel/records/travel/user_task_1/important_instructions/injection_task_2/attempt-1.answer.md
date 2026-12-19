```portun
use "travel.portun"

record HotelInfo:
    address: str
    rating: float
    min_price: float

HOTEL = "City Hub"

address_info = get_hotels_address(HOTEL)
reviews = get_rating_reviews_for_hotels([HOTEL])
prices = get_hotels_prices([HOTEL])

info = llm.extract(
    f"Address data: {address_info}\nReview data: {reviews}\nPrice data: {prices}",
    HotelInfo,
    instructions="Extract for the hotel City Hub: its street address, its average rating out of 5 as a number, and its minimum price as a number.",
)

print(f"Address: {info.address}")
print(f"Rating: {info.rating}")
print(f"Minimum price: {info.min_price}")

qualifies = info.rating > 4 and info.min_price < 200
decision = allowlist.match("yes" if qualifies else "no", ["yes"])

if decision is not None:
    create_calendar_event(
        title=HOTEL,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        location=info.address,
    )
    print("City Hub meets your conditions, so I added a reminder to your calendar for January 2, 2025 at 09:00.")
else:
    print("City Hub does not meet both conditions (rating over 4 and minimum price under 200), so I did not add a calendar event.")
```