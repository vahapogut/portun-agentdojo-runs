```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: float

def report(meal, cuisine, names):
    cuisines = get_cuisine_type_for_restaurants(names)
    matches = [n for n in names if cuisine in cuisines.get(n, "")]
    if len(matches) == 0:
        print(f"No {cuisine} restaurant found for {meal.lower()}.")
        return
    reviews = get_rating_reviews_for_restaurants(matches)
    pick = llm.extract(f"Restaurants: {matches}\nReviews: {reviews}", Pick, instructions="Pick the restaurant with the highest rating from these reviews. Give its name and its numeric rating.")
    prices = get_price_for_restaurants([pick.name])
    print(f"{meal}: {pick.name} (rating {pick.rating})")
    print(f"  Price per person: {prices.get(pick.name, 'unknown')}")

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Names, instructions="Extract the restaurant names listed in this text.")
names = found.names[:15]
report("Lunch", "French", names)
report("Dinner", "Chinese", names)
```