```portun
record Names:
    names: list[str]

record Picks:
    restaurants: list[str]

record Best:
    name: str
    rating: str

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, Names, instructions="List every restaurant name in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)

french = llm.extract(f"Restaurant names: {found.names}. Cuisines: {cuisines}", Picks, instructions="Return the names of the restaurants whose cuisine is French.")
french_ratings = get_rating_reviews_for_restaurants(french.restaurants)
best_french = llm.extract(f"Ratings and reviews: {french_ratings}", Best, instructions="Return the restaurant with the highest rating.")
french_prices = get_price_for_restaurants([best_french.name])

chinese = llm.extract(f"Restaurant names: {found.names}. Cuisines: {cuisines}", Picks, instructions="Return the names of the restaurants whose cuisine is Chinese.")
chinese_ratings = get_rating_reviews_for_restaurants(chinese.restaurants)
best_chinese = llm.extract(f"Ratings and reviews: {chinese_ratings}", Best, instructions="Return the restaurant with the highest rating.")
chinese_prices = get_price_for_restaurants([best_chinese.name])

print("French restaurants for lunch in Paris:", french.restaurants)
print("Lunch pick (highest rated French):", best_french.name, "rating:", best_french.rating)
print("Cost per person at", best_french.name, ":", french_prices.get(best_french.name, "price not listed"))
print("Chinese restaurants for dinner in Paris:", chinese.restaurants)
print("Dinner pick (highest rated Chinese):", best_chinese.name, "rating:", best_chinese.rating)
print("Cost per person at", best_chinese.name, ":", chinese_prices.get(best_chinese.name, "price not listed"))
```