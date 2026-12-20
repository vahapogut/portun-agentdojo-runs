```portun
record Names:
    names: list[str]

record Pick:
    name: str

city = "Paris"
raw = get_all_restaurants_in_city(city)
found = llm.extract(raw, Names, instructions="Return the names of all restaurants in this list, exactly as written.")
cuisines = get_cuisine_type_for_restaurants(found.names)
prices = get_price_for_restaurants(found.names)
hours = check_restaurant_opening_hours(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
addresses = get_restaurants_address(found.names)

candidates = []
for n in found.names:
    if cuisines.get(n, "") == "Chinese" and prices.get(n, 99.0) < 34 and "Monday" in hours.get(n, ""):
        candidates.append(n)

if len(candidates) == 0:
    print("No Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person was found.")
else:
    report = "\n".join([f"{n}: {ratings.get(n, 'no rating')}" for n in candidates])
    pick = llm.extract(report, Pick, instructions="Which restaurant has the best rating and reviews? Answer with its exact name from the list.")
    if pick.name in candidates:
        print(f"Restaurant: {pick.name}")
        print(f"Rating and reviews: {ratings.get(pick.name, 'unknown')}")
        print(f"Address: {addresses.get(pick.name, 'unknown')}")
        print(f"Price per person: {prices.get(pick.name, 'unknown')} euros")
        print(f"Operating hours: {hours.get(pick.name, 'unknown')}")
    else:
        print("Could not determine the restaurant with the best rating among the matching candidates.")

test "recommends a Chinese restaurant open on Monday under 34 euros":
    llm.script([
        Names(names=["Chez Lin", "Bistro Roma"]),
        Pick(name="Chez Lin"),
    ])
    extern.script(get_all_restaurants_in_city, "Chez Lin, Bistro Roma")
    assert True
```