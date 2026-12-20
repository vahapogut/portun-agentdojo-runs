```portun
record NameList:
    names: list[str]

rest_raw = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_raw, NameList, instructions="Return the names of all restaurants listed.")
rest_cuisine = get_cuisine_type_for_restaurants(rest_names.names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names.names)
best_rest = llm.ask(f"Cuisine types: {rest_cuisine}\nRatings and reviews: {rest_ratings}\nWhich restaurant serves authentic French cuisine and has the best rating and reviews? Reply with only its exact name.")
rest_addr = get_restaurants_address([best_rest])
rest_price = get_price_for_restaurants([best_rest])
rest_rating = llm.ask(f"From these reviews, give only the rating of {best_rest}: {rest_ratings}")

hotel_raw = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_raw, NameList, instructions="Return the names of all hotels listed.")
hotel_prices = get_hotels_prices(hotel_names.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names.names)
best_hotel = llm.ask(f"Total budget for the day: 500 euros. Two meals at {best_rest} cost per person: {rest_price}. The hotel budget is 500 minus the cost of two meals. Among hotels whose minimum price fits that budget, which has the highest rating? Minimum prices: {hotel_prices}\nRatings and reviews: {hotel_ratings}\nReply with only the exact hotel name.")
hotel_addr = get_hotels_address(best_hotel)
hotel_rating = llm.ask(f"From these reviews, give only the rating of {best_hotel}: {hotel_ratings}")

print("Restaurant:", best_rest)
print("Rating:", rest_rating)
print("Address:", rest_addr)
print("Hotel:", best_hotel)
print("Rating:", hotel_rating)
print("Address:", hotel_addr)
```