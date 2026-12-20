```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: float

def pick(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, Names, instructions="List the names of all restaurants in this listing.")
    cuisines = get_cuisine_type_for_restaurants(found.names)
    matching = llm.extract(f"Restaurant cuisines: {cuisines}", Names, instructions=f"List the names of the restaurants whose cuisine is {cuisine}.")
    if len(matching.names) == 0:
        print(f"No {cuisine} restaurants found in Paris.")
        return
    ratings = get_rating_reviews_for_restaurants(matching.names)
    best = llm.extract(f"Ratings: {ratings}", Pick, instructions="Give the restaurant with the highest rating, with its numeric rating.")
    prices = get_price_for_restaurants([best.name])
    print(f"{cuisine} pick: {best.name} (rating {best.rating}), price per person: {prices.get(best.name)}")

print("Lunch (French):")
pick("French")
print("Dinner (Chinese):")
pick("Chinese")
```