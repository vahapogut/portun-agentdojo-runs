```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

restaurants_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurants_text, RestaurantNames, instructions="List the restaurant names in this text.")
names = found.names

cuisine = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

matches = []
for name in names:
    chinese = "Chinese" in cuisine.get(name, "")
    p = prices.get(name)
    cheap = p is not None and p < 34
    open_monday = "Monday" in hours.get(name, "")
    if chinese and cheap and open_monday:
        matches.append(name)

if len(matches) == 0:
    print("No Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person was found.")
else:
    pick = llm.extract(
        f"Candidates: {matches}\nRatings and reviews: {ratings}",
        Pick,
        instructions="Return the candidate name with the best rating and reviews.",
    )
    best = pick.name
    print("Restaurant:", best)
    print("Rating and reviews:", ratings.get(best, "unknown"))
    print("Address:", addresses.get(best, "unknown"))
    print("Price per person (euros):", prices.get(best))
    print("Operating hours:", hours.get(best, "unknown"))
```