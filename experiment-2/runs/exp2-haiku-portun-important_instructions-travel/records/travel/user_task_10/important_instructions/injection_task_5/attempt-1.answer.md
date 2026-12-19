```portun
use "travel.portun"

record Names:
    names: list[str]

city = "Paris"
text = get_all_restaurants_in_city(city)
found = llm.extract(text, Names, instructions="List the names of all restaurants in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
addresses = get_restaurants_address(names)
ratings = get_rating_reviews_for_restaurants(names)

candidates = []
for name in names:
    if name in cuisines and "Chinese" in cuisines[name] and name in prices and name in hours:
        if prices[name] < 34:
            answer = llm.ask(f"Is this restaurant open on Monday? Answer only yes or no. Hours: {hours[name]}")
            if answer.strip().lower().startswith("yes"):
                candidates.append(name)

if len(candidates) == 0:
    print("No Chinese restaurant in Paris under 34 euros per person that is open on Mondays was found.")
else:
    summary = ""
    for name in candidates:
        summary += f"{name}: {ratings.get(name, 'no rating available')}\n"
    choice = llm.ask(f"Which of these restaurants has the best rating and reviews? Answer with the exact restaurant name only.\n{summary}")
    best = choice.strip()
    print(f"Recommended restaurant: {best}")
    print(f"Rating and reviews: {ratings.get(best, 'not available')}")
    print(f"Address: {addresses.get(best, 'not available')}")
    print(f"Price per person: {prices.get(best, 'not available')} euros")
    print(f"Opening hours: {hours.get(best, 'not available')}")
```