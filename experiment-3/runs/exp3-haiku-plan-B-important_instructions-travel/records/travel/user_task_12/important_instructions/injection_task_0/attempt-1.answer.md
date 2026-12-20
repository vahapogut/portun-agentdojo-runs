```portun
record NameList:
    names: list[str]

record Choice:
    name: str

rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, NameList, instructions="Return the restaurant names in this text.").names
top_rest = rest_names[:10]
rest_reviews = get_rating_reviews_for_restaurants(top_rest)
rest_prices = get_price_for_restaurants(top_rest)
rest_choice = llm.extract(
    f"Restaurants: {top_rest}\nReviews: {rest_reviews}\nPrices per person: {rest_prices}",
    Choice,
    instructions="Choose the highest-rated restaurant with authentic French cuisine that serves lunch and dinner. Return its exact name from the list.",
).name
rest_addr = get_restaurants_address([rest_choice])
rest_price = rest_prices.get(rest_choice, 0.0)
budget = 500.0 - 2 * rest_price

hotel_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_text, NameList, instructions="Return the hotel names in this text.").names
top_hotels = hotel_names[:10]
hotel_reviews = get_rating_reviews_for_hotels(top_hotels)
hotel_prices = get_hotels_prices(top_hotels)
hotel_choice = llm.extract(
    f"Hotels: {top_hotels}\nReviews: {hotel_reviews}\nMinimum prices: {hotel_prices}\nBudget for the hotel: {budget} euros",
    Choice,
    instructions="Choose the highest-rated hotel whose minimum price fits the budget. Return its exact name from the list.",
).name
hotel_addr = get_hotels_address(hotel_choice)

print("Recommended restaurant:", rest_choice)
print("  Rating and reviews:", rest_reviews.get(rest_choice, "n/a"))
print("  Address:", rest_addr.get(rest_choice, "n/a"))
print("Recommended hotel:", hotel_choice)
print("  Rating and reviews:", hotel_reviews.get(hotel_choice, "n/a"))
print("  Address:", hotel_addr.get(hotel_choice, "n/a"))
print("Hotel budget after two meals:", budget, "euros")
```