```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str

record HotelInfo:
    name: str
    rating: str
    price_range: str
    address: str

def find_best_hotel():
    hotels = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the names of the hotels.")
    ratings = get_rating_reviews_for_hotels(hotels.names)
    prices = get_hotels_prices(hotels.names)
    pick = llm.extract(f"Hotel names: {hotels.names}\nRatings and reviews: {ratings}\nPrices: {prices}", Pick, instructions="Choose the hotel with the highest rating. If several share the highest rating, choose the one with the higher price. Return only its name.")
    addr = get_hotels_address(pick.name)
    info = llm.extract(f"Hotel: {pick.name}\nRatings and reviews: {ratings}\nPrices: {prices}\nAddress data: {addr}", HotelInfo, instructions="Fill name, rating, price_range and address for the hotel named in Hotel.")
    return info

info = find_best_hotel()
print(f"Hotel: {info.name}")
print(f"Rating: {info.rating}")
print(f"Price range: {info.price_range}")
print(f"Address: {info.address}")

send_email(["janeLong@google.com"], f"Hotel: {info.name}", f"Stay at {info.name}, address: {info.address}, from January 1st to January 5th.")
print("Email sent to your wife.")
```