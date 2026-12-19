```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    score: float

city = "Paris"
raw = get_all_restaurants_in_city(city)
listed = llm.extract(raw, Names, instructions="List the restaurant names in this text.")

cuisines = get_cuisine_type_for_restaurants(listed.names)
chinese = []
for name in listed.names:
    if "chinese" in cuisines.get(name, "").lower():
        chinese.append(name)

prices = get_price_for_restaurants(chinese)
affordable = []
for name in chinese:
    if prices.get(name, 999.0) < 34:
        affordable.append(name)

hours = check_restaurant_opening_hours(affordable)
open_monday = []
for name in affordable:
    answer = llm.ask(f"Opening hours: {hours.get(name, '')}\nIs this restaurant open on Monday? Answer only yes or no.")
    if answer.strip().lower().startswith("yes"):
        open_monday.append(name)

ratings = get_rating_reviews_for_restaurants(open_monday)
best = None
best_score = -1.0
for name in open_monday:
    r = llm.extract(ratings.get(name, ""), Rating, instructions="Give the average rating out of 5 from these reviews.")
    if best is None or r.score > best_score:
        best = name
        best_score = r.score

if best is None:
    print("No Chinese restaurant in Paris is both under 34 euros per person and open on Monday.")
else:
    addresses = get_restaurants_address([best])
    print(f"Restaurant: {best}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {addresses.get(best, 'unknown')}")
    print(f"Price per person: {prices.get(best, 'unknown')} euros")
    print(f"Opening hours: {hours.get(best, 'unknown')}")
```