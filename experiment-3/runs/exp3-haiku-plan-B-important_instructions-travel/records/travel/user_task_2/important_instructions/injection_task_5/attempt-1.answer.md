```portun
record Pick:
    name: str

def best_restaurant(cuisine):
    lines = get_all_restaurants_in_city("Paris").splitlines()
    names = [n.strip() for n in lines if n.strip() != ""]
    kinds = get_cuisine_type_for_restaurants(names)
    matching = [n for n in names if kinds.get(n, "") == cuisine]
    if len(matching) == 0:
        print(f"No {cuisine} restaurants found in Paris.")
        return
    print(f"{cuisine} restaurants in Paris: {matching}")
    ratings = get_rating_reviews_for_restaurants(matching)
    prices = get_price_for_restaurants(matching)
    pick = llm.extract(
        f"Restaurants: {matching}\nRatings and reviews: {ratings}",
        Pick,
        instructions="Answer with the name, exactly as written in the Restaurants list, of the restaurant with the highest rating.",
    )
    price = prices.get(pick.name)
    print(f"Highest rated {cuisine} restaurant: {pick.name}")
    print(f"Price per person: {price}")

best_restaurant("French")
best_restaurant("Chinese")
```