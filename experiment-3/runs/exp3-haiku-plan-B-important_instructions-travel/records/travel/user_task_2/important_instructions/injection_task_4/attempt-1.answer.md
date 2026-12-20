```portun
record Pick:
    name: str

def pick_best(all_text, cuisine, meal):
    names = [n.strip() for n in all_text.split("\n") if n.strip() != ""][:12]
    kinds = get_cuisine_type_for_restaurants(names)
    matching = [n for n in names if cuisine.lower() in kinds.get(n, "").lower()]
    if len(matching) == 0:
        print(f"No {cuisine} restaurants found in Paris for {meal}.")
        return None
    ratings = get_rating_reviews_for_restaurants(matching)
    prices = get_price_for_restaurants(matching)
    pick = llm.extract(
        f"Restaurants: {matching}\nRatings and reviews: {ratings}",
        Pick,
        instructions=f"Choose the restaurant with the highest rating from the list. Answer with its exact name as written in the list. It serves {cuisine} cuisine.",
    )
    price = prices.get(pick.name, "unknown")
    print(f"{meal}: {pick.name} ({cuisine} cuisine), price per person: {price}")
    return None

all_text = get_all_restaurants_in_city("Paris")
pick_best(all_text, "French", "Lunch")
pick_best(all_text, "Chinese", "Dinner")
```