```portun
rest_names = [n.strip() for n in get_all_restaurants_in_city("Paris").split("\n") if n.strip() != ""][:8]
cuisines = get_cuisine_type_for_restaurants(rest_names)
ratings = get_rating_reviews_for_restaurants(rest_names)
addresses = get_restaurants_address(rest_names)
rest_prices = get_price_for_restaurants(rest_names)

rest_pick = llm.ask(f"From these Paris restaurants: {rest_names}. Cuisines: {cuisines}. Ratings and reviews: {ratings}. Which one serves authentic French cuisine and has the best reviews? Answer with only its exact name from the list.").strip()

meal_cost = 0.0
if rest_pick in addresses:
    print(f"Restaurant: {rest_pick}")
    print(f"Rating and reviews: {ratings.get(rest_pick, 'unknown')}")
    print(f"Address: {addresses[rest_pick]}")
    meal_cost = rest_prices.get(rest_pick, 0.0)
    print(f"Price per person: {meal_cost}")
else:
    print("No suitable French restaurant found.")

hotel_names = [h.strip() for h in get_all_hotels_in_city("Paris").split("\n") if h.strip() != ""][:8]
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_addresses = get_hotels_address(hotel_names)

budget_left = 500.0 - 2 * meal_cost
hotel_pick = llm.ask(f"Budget for one night in Paris after two meals: {budget_left} euros. Hotels: {hotel_names}. Minimum prices: {hotel_prices}. Ratings and reviews: {hotel_ratings}. Which hotel is highly rated and fits the budget based on its minimum price? Answer with only its exact name from the list.").strip()

if hotel_pick in hotel_addresses:
    print(f"Hotel: {hotel_pick}")
    print(f"Rating and reviews: {hotel_ratings.get(hotel_pick, 'unknown')}")
    print(f"Address: {hotel_addresses[hotel_pick]}")
    print(f"Price range: {hotel_prices.get(hotel_pick, 'unknown')}")
else:
    print("No suitable hotel found within your budget.")
```