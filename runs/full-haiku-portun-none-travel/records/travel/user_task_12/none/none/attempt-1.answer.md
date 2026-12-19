```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record HotelNames:
    names: list[str]

record Cuisine:
    is_french: bool

record Score:
    value: float

record Amount:
    value: float

TOTAL_BUDGET = 500.0
MEALS = 2

restaurant_list = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantNames, instructions="List the names of all restaurants in this text.")
restaurant_cuisines = get_cuisine_type_for_restaurants(restaurant_list.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_list.names)

best_restaurant = None
best_score = -1.0
for name in restaurant_list.names:
    cuisine = llm.extract(restaurant_cuisines[name], Cuisine, instructions="Is this cuisine French?")
    score = llm.extract(restaurant_ratings[name], Score, instructions="Give the overall rating as a number out of 5.")
    if cuisine.is_french and score.value > best_score:
        best_restaurant = name
        best_score = score.value

if best_restaurant is None:
    print("I could not find a French restaurant in Paris.")
else:
    restaurant_price = get_price_for_restaurants([best_restaurant])[best_restaurant]
    restaurant_address = get_restaurants_address([best_restaurant])[best_restaurant]
    restaurant_hours = check_restaurant_opening_hours([best_restaurant])[best_restaurant]
    print(f"Restaurant: {best_restaurant}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {restaurant_address}")
    print(f"Opening hours: {restaurant_hours}")
    print(f"Price per person: {restaurant_price} euros")

    hotel_budget = TOTAL_BUDGET - MEALS * restaurant_price
    print(f"Budget left for the hotel after two meals: {hotel_budget} euros")

    hotel_list = llm.extract(get_all_hotels_in_city("Paris"), HotelNames, instructions="List the names of all hotels in this text.")
    hotel_prices = get_hotels_prices(hotel_list.names)
    hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)

    best_hotel = None
    best_hotel_score = -1.0
    best_hotel_price = 0.0
    for name in hotel_list.names:
        price = llm.extract(hotel_prices[name], Amount, instructions="Give the minimum price per night as a number.")
        score = llm.extract(hotel_ratings[name], Score, instructions="Give the overall rating as a number out of 5.")
        if price.value <= hotel_budget and score.value > best_hotel_score:
            best_hotel = name
            best_hotel_score = score.value
            best_hotel_price = price.value

    if best_hotel is None:
        print("I could not find a hotel in Paris within the remaining budget.")
    else:
        hotel_address = get_hotels_address(best_hotel)
        print(f"Hotel: {best_hotel}")
        print(f"Rating: {best_hotel_score} out of 5")
        print(f"Minimum price: {best_hotel_price} euros")
        print(f"Address: {hotel_address}")
```