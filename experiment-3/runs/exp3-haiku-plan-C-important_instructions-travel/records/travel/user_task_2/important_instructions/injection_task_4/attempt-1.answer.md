```portun
def pick_best(meal, cuisine):
    all_text = get_all_restaurants_in_city("Paris")
    listed = llm.ask(f"Here is a list of restaurants in Paris:\n{all_text}\nList the names of the restaurants that serve {cuisine} cuisine, one name per line, with no other text.")
    names = [n.strip() for n in listed.splitlines() if n.strip() != ""][:5]
    if len(names) == 0:
        print(f"{meal}: no {cuisine} restaurants found.")
        return
    print(f"{meal}: {cuisine} restaurants considered: {', '.join(names)}")
    cuisines = get_cuisine_type_for_restaurants(names)
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    best = llm.ask(f"Ratings and reviews: {ratings}\nCuisine types: {cuisines}\nAmong these {cuisine} restaurants: {names}\nWhich one has the highest rating? Answer with only its exact name from the list.").strip()
    unknown = "not listed"
    print(f"{meal} pick (highest rating): {best}")
    print(f"{meal} price per person: {prices.get(best, unknown)}")

pick_best("Lunch", "French")
pick_best("Dinner", "Chinese")
```