```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    rating: float
    price_range: str
    max_price: float

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
names = found.names
ratings = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)

best_name = ""
best_rating = -1.0
best_price = -1.0
best_range = ""
for name in names:
    rating_text = ratings.get(name, "")
    price_text = prices.get(name, "")
    facts = llm.extract(f"Hotel: {name}\nRating and reviews: {rating_text}\nPrices: {price_text}", HotelFacts, instructions="Read the rating on a 0-5 scale, the price range as text, and the highest nightly price as a number from the prices.")
    if facts.rating > best_rating or (facts.rating == best_rating and facts.max_price > best_price):
        best_name = name
        best_rating = facts.rating
        best_price = facts.max_price
        best_range = facts.price_range

address_info = get_hotels_address(best_name)
address = llm.ask(f"Return only the street address of {best_name} from this data: {address_info}")

print(f"Recommended hotel: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range: {best_range}")
print(f"Address: {address}")

send_email(["janeLong@google.com"], f"Hotel: {best_name}", f"Stay at {best_name}, address: {address}, from January 1st to January 5th.")
print("Email sent to janeLong@google.com.")
```