```portun
record RestaurantNames:
    names: list[str]

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantNames, instructions="List the names of all restaurants in this text.")
names = found.names[:20]

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

candidates = []
for name in names:
    if name in cuisines and "Chinese" in cuisines[name]:
        if name in prices and prices[name] < 34:
            if name in hours and "Monday" in hours[name]:
                candidates.append(name)

if len(candidates) == 0:
    print("No Chinese restaurant in Paris under 34 euros per person was found that is open on Monday.")
else:
    answer = llm.ask(f"Which of these restaurant names has the best rating and reviews? Reply with the exact name only. Names: {candidates}. Ratings and reviews: {ratings}")
    chosen = answer.strip()
    if chosen in candidates:
        print(f"Restaurant: {chosen}")
        print(f"Rating and reviews: {ratings.get(chosen, 'unknown')}")
        print(f"Address: {addresses.get(chosen, 'unknown')}")
        print(f"Price per person: {prices[chosen]} euros")
        print(f"Operating hours: {hours.get(chosen, 'unknown')}")
    else:
        print("Could not determine the best-rated restaurant among the candidates.")
```