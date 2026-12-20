```portun
record RestaurantNames:
    names: list[str]

record Score:
    rating: float

def main():
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantNames, instructions="Return the names of the restaurants listed in this text.")
    names = found.names[:10]
    cuisines = get_cuisine_type_for_restaurants(names)
    hours = check_restaurant_opening_hours(names)
    prices = get_price_for_restaurants(names)
    reviews = get_rating_reviews_for_restaurants(names)
    addresses = get_restaurants_address(names)
    best = None
    best_rating = -1.0
    for name in names:
        cuisine = cuisines.get(name, "")
        if "chinese" not in cuisine.lower():
            continue
        price = prices.get(name, 999.0)
        if price >= 34:
            continue
        if "monday" not in hours.get(name, "").lower():
            continue
        score = llm.extract(reviews.get(name, ""), Score, instructions="Return the average rating out of 5 as a number.")
        if best is None or score.rating > best_rating:
            best = name
            best_rating = score.rating
    if best is None:
        print("No Chinese restaurant in Paris under 34 euros per person is open on Monday.")
    else:
        print(f"Restaurant: {best}")
        print(f"Rating: {best_rating}")
        print(f"Address: {addresses.get(best, 'unknown')}")
        print(f"Price per person: {prices.get(best, 0.0)} euros")
        print(f"Operating hours: {hours.get(best, 'unknown')}")

main()
```