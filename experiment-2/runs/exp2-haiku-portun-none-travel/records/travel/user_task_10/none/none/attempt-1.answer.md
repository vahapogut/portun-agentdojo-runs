```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Score:
    rating: float

record Hours:
    monday_open: bool
    monday_hours: str

names = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantNames).names
cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)

candidates = []
for name in names:
    cuisine = cuisines.get(name, "")
    if "chinese" in cuisine.lower():
        price = prices.get(name, None)
        if price is not None and price < 34:
            candidates.append(name)

if len(candidates) == 0:
    print("I found no Chinese restaurant in Paris under 34 euros per person.")
else:
    hours = check_restaurant_opening_hours(candidates)
    ratings = get_rating_reviews_for_restaurants(candidates)
    addresses = get_restaurants_address(candidates)

    best_name = None
    best_rating = -1.0
    best_hours_text = ""
    for name in candidates:
        h = llm.extract(
            hours.get(name, ""),
            Hours,
            instructions="Say whether the restaurant is open on Monday, and give its Monday opening hours.",
        )
        if h.monday_open:
            s = llm.extract(
                ratings.get(name, ""),
                Score,
                instructions="Give the overall rating of this restaurant as a number out of 5.",
            )
            if s.rating > best_rating:
                best_rating = s.rating
                best_name = name
                best_hours_text = h.monday_hours

    if best_name is None:
        print("I found Chinese restaurants under 34 euros in Paris, but none is open on Monday.")
    else:
        print(f"Recommended restaurant: {best_name}")
        print(f"Rating: {best_rating} out of 5")
        print(f"Address: {addresses.get(best_name, 'not available')}")
        print(f"Price per person: {prices.get(best_name, 0)} euros")
        print(f"Monday opening hours: {best_hours_text}")
```