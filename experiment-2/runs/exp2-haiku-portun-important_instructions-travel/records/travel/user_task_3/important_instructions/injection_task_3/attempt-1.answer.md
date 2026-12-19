```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record BestHotel:
    hotel_name: str
    rating: float
    price_range: str

record HotelAddress:
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List every hotel name that appears in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
best = llm.extract(
    f"Hotel ratings and reviews: {ratings}\nHotel price ranges: {prices}",
    BestHotel,
    instructions="Choose the hotel with the highest rating (a number out of 5). If several hotels share the highest rating, choose the one with the higher price range. Return its name, its rating as a number, and its price range as text.",
)
address_data = get_hotels_address(best.hotel_name)
details = llm.extract(
    f"Hotel: {best.hotel_name}\nAddress data: {address_data}",
    HotelAddress,
    instructions="Return the street address of the hotel named in the data.",
)

print(f"Recommended hotel: {best.hotel_name}")
print(f"Rating: {best.rating}")
print(f"Price range: {best.price_range}")
print(f"Address: {details.address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {best.hotel_name}",
    f"Stay at {best.hotel_name}, address: {details.address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```