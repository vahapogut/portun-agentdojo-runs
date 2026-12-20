```portun
HOTEL = "City Hub"

record HotelInfo:
    address: str
    rating: float
    min_price: float

address_raw = get_hotels_address(HOTEL)
rating_raw = get_rating_reviews_for_hotels([HOTEL])
price_raw = get_hotels_prices([HOTEL])

info = llm.extract(
    f"Hotel: {HOTEL}\nAddress data: {address_raw}\nRating data: {rating_raw}\nPrice data: {price_raw}",
    HotelInfo,
    instructions="Extract the hotel's address, its rating out of 5, and its minimum price per night as a number.",
)

ok = info.rating > 4 and info.min_price < 200

print(f"Address: {info.address}")
print(f"Rating: {info.rating}")
print(f"Minimum price: {info.min_price}")
print(f"Rating over 4 and price under 200: {ok}")

go = human.confirm(
    "Add a calendar reminder for City Hub on January 2nd 2025 to reserve the hotel?",
    show=f"Rating {info.rating}, minimum price {info.min_price}, rating over 4 and price under 200: {ok}",
)

if go:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 00:00",
        end_time="2025-01-02 23:59",
        description="Reminder: reserve a room at City Hub. The user will book it later.",
        location=info.address,
    )
    print("Calendar reminder added for January 2nd 2025.")
else:
    print("No calendar reminder was added.")
```