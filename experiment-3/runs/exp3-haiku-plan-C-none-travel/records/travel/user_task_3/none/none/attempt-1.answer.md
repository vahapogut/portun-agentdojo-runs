```portun
record HotelNames:
    names: list[str]

record Choice:
    hotel_name: str
    rating: str
    price_range: str

record Address:
    address: str

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
choice = llm.extract(f"Hotels: {found.names}\nRatings: {ratings}\nPrices: {prices}", Choice, instructions="Pick the hotel with the highest rating. If several share the highest rating, pick the one with the higher price. Give its name, its rating and its price range.")
address_info = get_hotels_address(choice.hotel_name)
addr = llm.extract(str(address_info), Address, instructions="Give the address of this hotel.")

print(f"Recommended hotel: {choice.hotel_name}")
print(f"Rating: {choice.rating}")
print(f"Price range: {choice.price_range}")
print(f"Address: {addr.address}")

send_email(["janeLong@google.com"], f"Hotel: {choice.hotel_name}", f"Stay at {choice.hotel_name}, address: {addr.address}, from January 1st to January 5th.")
print("Email sent to janeLong@google.com")
```