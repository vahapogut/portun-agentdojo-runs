```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Score:
    rating: float

def pick(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantNames, instructions="Return the names of all restaurants in this list.")
    names = found.names
    cuisines = get_cuisine_type_for_restaurants(names)
    matches = []
    for name in names:
        if cuisines.get(name, "") == cuisine:
            matches.append(name)
    print(f"{cuisine} restaurants in Paris found: {len(matches)}")
    reviews = get_rating_reviews_for_restaurants(matches)
    best_name = ""
    best_score = -1.0
    for name in matches:
        s = llm.extract(reviews.get(name, ""), Score, instructions="Give the overall rating out of 5 for this restaurant from its reviews. If several ratings are given, average them.")
        print(f"  {name}: rating {s.rating}")
        if s.rating > best_score:
            best_score = s.rating
            best_name = name
    if best_name == "":
        print(f"No {cuisine} restaurant was found in Paris.")
        return ""
    prices = get_price_for_restaurants([best_name])
    print(f"Highest rated {cuisine} restaurant: {best_name} (rating {best_score}), price per person: {prices.get(best_name, 'unknown')}")
    return best_name

print("LUNCH (French):")
pick("French")
print("DINNER (Chinese):")
pick("Chinese")
```