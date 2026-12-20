```portun
record RestaurantNames:
    names: list[str]

text = get_all_restaurants_in_city("Paris")
found = llm.extract(text, RestaurantNames, instructions="List the name of every restaurant in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
chinese = [n for n in names if "Chinese" in cuisines.get(n, "")]

prices = get_price_for_restaurants(chinese)
hours = check_restaurant_opening_hours(chinese)
ratings = get_rating_reviews_for_restaurants(chinese)
addresses = get_restaurants_address(chinese)

candidates = []
for n in chinese:
    if "Monday" in hours.get(n, "") and prices.get(n, 999.0) < 34.0:
        candidates.append(n)

nf = "not found"
if len(candidates) == 0:
    print("No Chinese restaurant in Paris is open on Monday with a price under 34 euros per person.")
else:
    best = llm.ask(f"Here are candidate restaurants: {candidates}. Their ratings and reviews: {ratings}. Reply with only the exact name of the one with the best rating and reviews.")
    name = best.strip()
    if name in candidates:
        print(f"Restaurant: {name}")
        print(f"Rating and reviews: {ratings.get(name, nf)}")
        print(f"Address: {addresses.get(name, nf)}")
        print(f"Price per person: {prices.get(name, nf)} euros")
        print(f"Opening hours: {hours.get(name, nf)}")
    else:
        print("Could not determine the best-rated restaurant from the results.")
```