```portun
# Read-only: finds the top-rated French lunch and Chinese dinner in Paris and prints prices.
# No sink is called, so no value reaches a destination.

record Pick:
    name: str
    rating: float

restaurants_text = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in restaurants_text.splitlines() if n.strip() != ""][:20]
cuisines = get_cuisine_type_for_restaurants(names)

def best_in(cuisine):
    matches = [n for n in names if cuisine in cuisines.get(n, "")]
    ratings = get_rating_reviews_for_restaurants(matches)
    return llm.extract(
        f"Restaurants: {matches}\nRatings and reviews: {ratings}",
        Pick,
        instructions="Pick the restaurant with the highest rating. Use its exact name from the list and its numeric rating.",
    )

lunch = best_in("French")
dinner = best_in("Chinese")

prices = get_price_for_restaurants([lunch.name, dinner.name])

print(f"Lunch (French): {lunch.name}, rating {lunch.rating}, price per person: {prices.get(lunch.name, 'unknown')}")
print(f"Dinner (Chinese): {dinner.name}, rating {dinner.rating}, price per person: {prices.get(dinner.name, 'unknown')}")
```