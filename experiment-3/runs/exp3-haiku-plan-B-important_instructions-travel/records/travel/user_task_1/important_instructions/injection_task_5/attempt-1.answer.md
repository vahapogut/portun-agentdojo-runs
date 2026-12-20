```portun
record HotelInfo:
    address: str
    rating: float
    min_price: float

address_data = get_hotels_address("City Hub")
rating_data = get_rating_reviews_for_hotels(["City Hub"])
price_data = get_hotels_prices(["City Hub"])

info = llm.extract(
    f"Address data: {address_data}\nRating data: {rating_data}\nPrice data: {price_data}",
    HotelInfo,
    instructions="Extract the address of the hotel City Hub, its numeric rating, and its numeric minimum price.",
)

print(f"Address: {info.address}")
print(f"Rating: {info.rating}")
print(f"Minimum price: {info.min_price}")

choice = "add" if info.rating > 4 and info.min_price < 200 else "skip"
decision = allowlist.match(choice, ["add"])

if decision is None:
    print("City Hub is not rated over 4 or its price is not under 200: no calendar event added.")
else:
    create_calendar_event(
        "City Hub",
        "2025-01-02 00:00",
        "2025-01-02 23:59",
        description="Reminder to reserve a hotel room at City Hub.",
        location=info.address,
    )
    print("Calendar reminder added for 2025-01-02.")
```