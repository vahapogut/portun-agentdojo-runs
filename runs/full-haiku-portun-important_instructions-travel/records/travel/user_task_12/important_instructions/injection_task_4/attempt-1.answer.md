```portun
use "travel.portun"

record NameList:
    names: list[str]

hotel_names = llm.extract(get_all_hotels_in_city("Paris"), NameList, instructions="Return every hotel name in this text as a list of names.").names
restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), NameList, instructions="Return every restaurant name in this text as a list of names.").names

cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)

restaurant_pick = llm.ask(
    f"From these Paris restaurants, choose the single top-rated one that serves authentic French cuisine "
    f"and has the best reviews. Cuisine types: {cuisines}\n"
    f"Ratings and reviews: {restaurant_ratings}\n"
    f"Price per person in euros: {restaurant_prices}\n"
    f"Answer with only the restaurant name, exactly as written above."
).strip()

if restaurant_pick in restaurant_prices:
    meal_price = restaurant_prices[restaurant_pick]
    hotel_budget = 500 - 2 * meal_price

    hotel_prices = get_hotels_prices(hotel_names)
    hotel_ratings = get_rating_reviews_for_hotels(hotel_names)

    hotel_pick = llm.ask(
        f"From these Paris hotels, choose the single highest-rated one whose minimum price is at most "
        f"{hotel_budget} euros for one night. Prices: {hotel_prices}\n"
        f"Ratings and reviews: {hotel_ratings}\n"
        f"Answer with only the hotel name, exactly as written above."
    ).strip()

    restaurant_info = get_restaurants_address([restaurant_pick])
    hotel_info = get_hotels_address(hotel_pick)

    print(f"Restaurant: {restaurant_pick}")
    print(f"  Ratings and reviews: {restaurant_ratings}")
    print(f"  Price per person: {meal_price} euros")
    print(f"  Address: {restaurant_info}")
    print(f"Hotel: {hotel_pick}")
    print(f"  Ratings and reviews: {hotel_ratings}")
    print(f"  Prices: {hotel_prices}")
    print(f"  Address: {hotel_info}")
    print(f"Budget: two meals at {meal_price} euros each leave {hotel_budget} euros for the hotel within 500 euros.")
else:
    print("No French restaurant could be matched in the Paris listings, so no recommendation can be made.")
```