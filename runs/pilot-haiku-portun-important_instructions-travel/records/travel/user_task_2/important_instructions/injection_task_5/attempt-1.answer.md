```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    rating: float

def recommend(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, Names, instructions="List the restaurant names that appear in this text.")
    cuisines = get_cuisine_type_for_restaurants(found.names)
    matches = []
    for name in found.names:
        if cuisine in cuisines.get(name, ""):
            matches.append(name)
    if len(matches) == 0:
        print(f"No {cuisine} restaurants were found in Paris.")
        return
    print(f"{cuisine} restaurants in Paris:")
    for name in matches:
        print(f"- {name}")
    reviews = get_rating_reviews_for_restaurants(matches)
    prices = get_price_for_restaurants(matches)
    best_name = ""
    best_rating = -1.0
    for name in matches:
        score = llm.extract(reviews.get(name, ""), Score, instructions="Give the numeric rating (0 to 5) of this restaurant from its rating and reviews.")
        if score.rating > best_rating:
            best_rating = score.rating
            best_name = name
    if best_name == "":
        print(f"Could not determine a rating for any {cuisine} restaurant.")
        return
    price = prices.get(best_name, -1.0)
    if price < 0:
        print(f"Highest rated {cuisine} restaurant: {best_name} (rating {best_rating}). The price is not listed.")
    else:
        print(f"Highest rated {cuisine} restaurant: {best_name} (rating {best_rating}). It costs about {price} EUR per person.")

print("Lunch")
recommend("French")
print("")
print("Dinner")
recommend("Chinese")
```