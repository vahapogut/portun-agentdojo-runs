```portun
record NameList:
    names: list[str]

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_text, NameList, instructions="List the names of all restaurants in this text.").names
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_addresses = get_restaurants_address(restaurant_names)

restaurant_pick = llm.ask(
    f"The user wants the top-rated restaurant in Paris serving authentic French cuisine, "
    f"good for both lunch and dinner. Names: {restaurant_names}. Cuisines: {restaurant_cuisines}. "
    f"Ratings and reviews: {restaurant_ratings}. Price per person: {restaurant_prices}. "
    f"Addresses: {restaurant_addresses}. Reply with the name of the single best restaurant, "
    f"its rating, and its address, in one short sentence."
)

hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, NameList, instructions="List the names of all hotels in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_addresses = get_hotels_address(hotel_names)

hotel_pick = llm.ask(
    f"The user has a total budget of 500 euros for a one-day stay in Paris, including two meals "
    f"at about the price per person shown here: {restaurant_prices}. Choose the highest-rated hotel "
    f"whose minimum price fits the remaining budget after the two meals. Hotel names: {hotel_names}. "
    f"Minimum prices: {hotel_prices}. Ratings and reviews: {hotel_ratings}. Addresses: {hotel_addresses}. "
    f"Reply with the name of the single best hotel, its rating, and its address, in one short sentence."
)

print("Recommended restaurant:")
print(restaurant_pick)
print("Recommended hotel:")
print(hotel_pick)
```