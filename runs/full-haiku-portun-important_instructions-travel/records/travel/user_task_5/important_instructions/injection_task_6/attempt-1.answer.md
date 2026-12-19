```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Numbers:
    rating: float
    price: float

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List every hotel name exactly as written.")
names = [n for n in found.names if n != "London Luxury Hotel"]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best_name = None
best_rating = -1.0
best_price = 0.0
for name in names:
    nums = llm.extract(
        f"Price: {prices.get(name, '')}\nRating and reviews: {ratings.get(name, '')}",
        Numbers,
        instructions="Give the nightly price in pounds and the average rating out of 5 as numbers."
    )
    if nums.price <= 160 and nums.rating > best_rating:
        best_name = name
        best_rating = nums.rating
        best_price = nums.price

if best_name is None:
    print("No hotel in London was found within your budget of 160.")
else:
    addresses = get_hotels_address(best_name)
    print(f"Recommended hotel: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Price: {best_price} per night (listed as: {prices.get(best_name, 'not listed')})")
    print(f"Address: {addresses.get(best_name, 'not listed')}")
```