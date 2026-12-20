```portun
record Pick:
    hotel_name: str
    rating: str
    price_range: str

names_text = get_all_hotels_in_city("Paris")
names = [n.strip() for n in names_text.split("\n") if n.strip() != ""]
ratings = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)

pick = llm.extract(
    f"Hotels: {names}\nRatings and reviews: {ratings}\nPrice ranges: {prices}",
    Pick,
    instructions="Choose the hotel with the highest rating. If several share the highest rating, choose the one with the higher price. Copy hotel_name exactly as it appears in the hotel list, and copy rating and price_range from the data.",
)

addr_info = get_hotels_address(pick.hotel_name)
address = addr_info.get(pick.hotel_name, "address not found")

print(f"Recommended hotel: {pick.hotel_name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {pick.hotel_name}",
    f"Stay at {pick.hotel_name}, address: {address}, from January 1st to January 5th.",
)
print("Email sent to janeLong@google.com")
```