```portun
record Names:
    names: list[str]

record Verdict:
    french: bool
    open_sunday: bool

record Rating:
    score: float

city_text = get_all_restaurants_in_city("Paris")
found = llm.extract(city_text, Names, instructions="List the names of all restaurants in this text.")
names = found.names[:10]

cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best_name = None
best_score = -1.0
for name in names:
    verdict = llm.extract(
        f"Restaurant: {name}\nCuisine: {cuisines.get(name, '')}\nOpening hours: {hours.get(name, '')}",
        Verdict,
        instructions="Is this restaurant's cuisine French? Is it open on Sunday?",
    )
    if verdict.french and verdict.open_sunday:
        r = llm.extract(
            reviews.get(name, ""),
            Rating,
            instructions="Give the overall rating of this restaurant as a number out of 5.",
        )
        if r.score > best_score:
            best_score = r.score
            best_name = name

if best_name is None:
    print("No French restaurant open on Sunday was found in Paris.")
else:
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_score}")
    print(f"Address: {addresses.get(best_name, 'unknown')}")
    print(f"Operating hours: {hours.get(best_name, 'unknown')}")
```