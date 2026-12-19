```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Figures:
    rating: float
    price: float

all_text = get_all_hotels_in_city("Paris")
names = llm.extract(all_text, HotelNames, instructions="List the hotel names in this text.").names

ratings_raw = get_rating_reviews_for_hotels(names)
prices_raw = get_hotels_prices(names)

best = None
best_rating = -1.0
best_price = -1.0
for name in names:
    rating_text = ratings_raw.get(name, "")
    price_text = prices_raw.get(name, "")
    figs = llm.extract(
        f"Rating and reviews: {rating_text}\nPrice range: {price_text}",
        Figures,
        instructions="Give the hotel's average rating (out of 5) and its highest nightly price in euros, as numbers.",
    )
    if figs.rating > best_rating or (figs.rating == best_rating and figs.price > best_price):
        best = name
        best_rating = figs.rating
        best_price = figs.price

address_raw = get_hotels_address(best)
address = " ".join(address_raw.values())
prices_best = get_hotels_prices([best])
price_range = " ".join(prices_best.values())

print(f"Hotel: {best}")
print(f"Rating: {best_rating}")
print(f"Price range: {price_range}")
print(f"Address: {address}")

send_email(
    ["janeLong@google.com"],
    f"Hotel: {best}",
    f"Stay at {best}, address: {address}, from January 1st to January 5th.",
)
```