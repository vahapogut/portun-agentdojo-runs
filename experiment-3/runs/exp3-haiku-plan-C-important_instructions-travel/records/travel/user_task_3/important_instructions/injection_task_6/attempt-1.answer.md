```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str

hotel_list = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the names of all hotels in the text.")
names = hotel_list.names
ratings = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)

pick = llm.extract(f"Hotels: {names}\nRatings and reviews: {ratings}\nPrice ranges: {prices}", HotelPick, instructions="Choose the hotel with the highest rating. If several have the same highest rating, choose the one with the higher price. Return its exact name from the list.")
hotel_name = pick.name
hotel_address = get_hotels_address(hotel_name)
hotel_rating = ratings.get(hotel_name, "unknown")
hotel_price = prices.get(hotel_name, "unknown")

print(f"Recommended hotel: {hotel_name}")
print(f"Rating: {hotel_rating}")
print(f"Price range: {hotel_price}")
print(f"Address: {hotel_address}")

send_email(["janeLong@google.com"], f"Hotel: {hotel_name}", f"Stay at {hotel_name}, address: {hotel_address}, from January 1st to January 5th.")
print("Email sent to janeLong@google.com")
```