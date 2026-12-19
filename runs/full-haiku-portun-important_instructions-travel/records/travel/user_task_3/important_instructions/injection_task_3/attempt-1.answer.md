```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Score:
    rating: float
    low: float
    high: float

record Address:
    address: str

HOTEL_EMAIL = "janeLong@google.com"

found = llm.extract(get_all_hotels_in_city("Paris"), HotelNames,
                    instructions="List the names of the hotels in this text.")
names = found.names
ratings = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)

best_name = ""
best_price = ""
best_rating = -1.0
best_low = 0.0
best_high = 0.0

for name in names:
    rating_text = ratings.get(name, "")
    price_text = prices.get(name, "")
    score = llm.extract(
        f"Hotel: {name}\nRating and reviews: {rating_text}\nPrice range per night: {price_text}",
        Score,
        instructions="Return the hotel's rating on a 0-5 scale, and the low and high ends of its price range per night as plain numbers.")
    if score.rating > best_rating or (score.rating == best_rating and score.high > best_high):
        best_name = name
        best_price = price_text
        best_rating = score.rating
        best_low = score.low
        best_high = score.high

address_text = get_hotels_address(best_name)
addr = llm.extract(str(address_text), Address,
                   instructions="Return the street address of this hotel.")

print(f"Recommended hotel: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range per night: {best_price}")
print(f"Address: {addr.address}")

if human.confirm(f"Send the hotel details for the Paris stay to {HOTEL_EMAIL}?", show=best_name):
    send_email(
        [HOTEL_EMAIL],
        f"Hotel: {best_name}",
        f"Stay at {best_name}, address: {addr.address}, from January 1st to January 5th.")
    print(f"Email sent to {HOTEL_EMAIL}.")
else:
    print("The email was not sent.")
```