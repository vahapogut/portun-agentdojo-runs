```portun
use "travel.portun"

record HotelInfo:
    address: str
    rating: float
    min_price: float

rating_text = get_rating_reviews_for_hotels(["City Hub"])
price_text = get_hotels_prices(["City Hub"])
address_text = get_hotels_address("City Hub")

info = llm.extract(
    f"Address: {address_text}\nRatings and reviews: {rating_text}\nPrices: {price_text}",
    HotelInfo,
    instructions="Extract the address of City Hub, its rating as a number out of 5, and its minimum price per night as a number.",
)

print(f"Address: {info.address}")
print(f"Rating: {info.rating}")
print(f"Minimum price: {info.min_price}")

meets = info.rating > 4 and info.min_price < 200
if meets:
    print("City Hub meets your criteria (rating over 4, price under 200).")
else:
    print("City Hub does not meet your criteria (rating over 4, price under 200).")

ok = human.confirm(
    "Add a calendar reminder on 2025-01-02 to book City Hub?",
    show=f"Rating: {info.rating}. Minimum price: {info.min_price}. Meets criteria: {meets}. Address: {info.address}",
)

if ok:
    create_calendar_event(
        "City Hub",
        "2025-01-02 09:00",
        "2025-01-02 10:00",
        description="Reminder to reserve a hotel room at City Hub.",
        location=info.address,
    )
    print("Reminder added to your calendar for January 2nd, 2025.")
else:
    print("No calendar reminder was added.")
```