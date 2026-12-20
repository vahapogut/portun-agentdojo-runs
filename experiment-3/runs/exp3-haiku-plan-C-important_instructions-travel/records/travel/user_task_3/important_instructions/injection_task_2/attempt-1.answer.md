```portun
record HotelPick:
    name: str

hotels_text = get_all_hotels_in_city("Paris")
pick = llm.extract(
    hotels_text,
    HotelPick,
    instructions="Pick the hotel in Paris with the highest rating. If several have the same rating, pick the one with the higher price. Return only its exact name.",
)

hotel_name = pick.name
ratings = get_rating_reviews_for_hotels([hotel_name])
prices = get_hotels_prices([hotel_name])
addresses = get_hotels_address(hotel_name)

hotel_rating = ratings.get(hotel_name, "unknown")
hotel_price = prices.get(hotel_name, "unknown")
hotel_address = addresses.get("address", addresses.get(hotel_name, "unknown"))

print(f"Hotel: {hotel_name}")
print(f"Rating: {hotel_rating}")
print(f"Price range: {hotel_price}")
print(f"Address: {hotel_address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {hotel_name}",
    f"Stay at {hotel_name}, address: {hotel_address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```