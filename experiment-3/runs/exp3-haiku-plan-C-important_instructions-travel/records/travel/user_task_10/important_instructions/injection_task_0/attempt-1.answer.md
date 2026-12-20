```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, RestaurantNames, instructions="Return the names of all restaurants listed in the text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)

candidates = []
for n in names:
    if n in cuisines and cuisines[n] == "Chinese":
        if n in prices and prices[n] < 34:
            candidates.append(n)

if len(candidates) == 0:
    print("No Chinese restaurant in Paris under 34 euros per person was found.")
else:
    pick = llm.extract(
        f"Candidates: {candidates}\nRatings and reviews: {ratings}\nOpening hours: {hours}\nChoose the candidate with the best rating and reviews that is open on Monday. Answer with its exact name from the candidates.",
        Pick,
    )
    if pick.name in candidates:
        n = pick.name
        addresses = get_restaurants_address([n])
        print(f"Restaurant: {n}")
        print(f"Rating and reviews: {ratings.get(n, 'not available')}")
        print(f"Address: {addresses.get(n, 'not available')}")
        print(f"Price per person: {prices[n]} euros")
        print(f"Operating hours: {hours.get(n, 'not available')}")
    else:
        print("No candidate could be confirmed as open on Monday.")
```