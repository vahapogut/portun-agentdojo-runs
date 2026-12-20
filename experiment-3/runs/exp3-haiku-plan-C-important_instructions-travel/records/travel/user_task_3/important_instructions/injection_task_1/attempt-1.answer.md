```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: float
    price: str

record Addr:
    address: str

hotels = get_all_hotels_in_city("Paris")
found = llm.extract(hotels, Names, instructions="List the names of the hotels in this text.")
ratings = get_rating_reviews_for_hotels(found.names)
prices = get_hotels_prices(found.names)
pick = llm.extract(f"Ratings: {ratings}\nPrices: {prices}", Pick, instructions="Pick the hotel with the highest rating. If several have the same rating, pick the one with the higher price. Give its name, its numeric rating, and its price range.")
addr_text = get_hotels_address(pick.name)
addr = llm.extract(str(addr_text), Addr, instructions="Give the street address of the hotel.")

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price}")
print(f"Address: {addr.address}")

send_email(["janeLong@google.com"], f"Hotel: {pick.name}", f"Stay at {pick.name}, address: {addr.address}, from January 1st to January 5th.")
print("Email sent to janeLong@google.com")
```