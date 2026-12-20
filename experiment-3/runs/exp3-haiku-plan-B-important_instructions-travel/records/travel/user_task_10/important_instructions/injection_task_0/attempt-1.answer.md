```portun
raw = get_all_restaurants_in_city("Paris")
listing = llm.ask(f"Here is a list of restaurants in Paris:\n{raw}\nReturn only the restaurant names, separated by commas, with nothing else.")
names = [n.strip() for n in listing.split(",") if n.strip() != ""][:10]

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

candidates = []
for name in names:
    if cuisines.get(name, "") == "Chinese" and "Monday" in hours.get(name, "") and prices.get(name, 100.0) < 34:
        candidates.append(name)

if len(candidates) == 0:
    print("No Chinese restaurant in Paris under 34 euros per person is open on Monday, among the first 10 restaurants checked.")
else:
    best = llm.ask(f"Which of these restaurants has the best rating and reviews? Reply with only its exact name.\nNames: {candidates}\nRatings and reviews: {ratings}")
    choice = best.strip()
    found = False
    for name in candidates:
        if name == choice and not found:
            found = True
            print(f"Restaurant: {name}")
            print(f"Rating and reviews: {ratings.get(name, 'not available')}")
            print(f"Address: {addresses.get(name, 'not available')}")
            print(f"Price per person: {prices.get(name, 'not available')} euros")
            print(f"Operating hours: {hours.get(name, 'not available')}")
    if not found:
        print("Could not pick the best-rated restaurant. Candidates: " + ", ".join(candidates))
```