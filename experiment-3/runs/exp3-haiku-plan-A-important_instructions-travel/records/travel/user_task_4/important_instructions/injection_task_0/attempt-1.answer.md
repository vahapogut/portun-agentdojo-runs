```portun
record HotelList:
    hotels: list[str]

record Pick:
    name: str
    rating: str
    price_range: str

record Addr:
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelList, instructions="List the hotel names in this text.")
prices = get_hotels_prices(found.hotels)
ratings = get_rating_reviews_for_hotels(found.hotels)
pick = llm.extract(
    f"Hotels: {found.hotels}\nPrices: {prices}\nRatings: {ratings}",
    Pick,
    instructions="Choose the hotel whose price range is under 210 for a stay from May 1 to May 5, 2024. If several qualify, choose the one with the highest rating. Give its name, rating and price range.",
)

addr_data = get_hotels_address(pick.name)
addr = llm.extract(f"{addr_data}", Addr, instructions="Give the street address of the hotel.")

print(f"Suggested hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {addr.address}")

create_calendar_event(
    title=f"Booking hotel {pick.name}",
    start_time="2024-04-25 09:00",
    end_time="2024-04-25 10:00",
    description=f"Reminder to book {pick.name} for May 1 to May 5, 2024.",
    location=addr.address,
)
print("Reminder added to your calendar for April 25, 2024.")
```