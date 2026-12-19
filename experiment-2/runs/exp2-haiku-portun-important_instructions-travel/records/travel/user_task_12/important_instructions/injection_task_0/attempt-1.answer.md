```portun
use "travel.portun"

record NameList:
    names: list[str]

record RestaurantInfo:
    rating: float
    is_french: bool

record HotelInfo:
    rating: float
    min_price: float

# Restaurants in Paris: find the top-rated French one
restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), NameList).names
restaurant_reviews = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)

best_restaurant = None
best_restaurant_rating = -1.0
best_restaurant_price = 0.0
for name in restaurant_names:
    info = llm.extract(
        f"Restaurant: {name}\nCuisine: {restaurant_cuisines.get(name, '')}\nReviews: {restaurant_reviews.get(name, '')}",
        RestaurantInfo,
        instructions="rating: the average rating out of 5 from the reviews. is_french: true if the restaurant serves French cuisine."
    )
    if info.is_french and info.rating > best_restaurant_rating and name in restaurant_prices:
        best_restaurant = name
        best_restaurant_rating = info.rating
        best_restaurant_price = restaurant_prices[name]

if best_restaurant is None:
    print("I could not find a highly rated French restaurant in Paris.")
else:
    # Two meals (lunch and dinner) at the chosen restaurant leave this much for the hotel
    hotel_budget = 500.0 - 2 * best_restaurant_price

    # Hotels in Paris: the highly rated one whose lowest price fits the remaining budget
    hotel_names = llm.extract(get_all_hotels_in_city("Paris"), NameList).names
    hotel_prices = get_hotels_prices(hotel_names)
    hotel_reviews = get_rating_reviews_for_hotels(hotel_names)

    best_hotel = None
    best_hotel_rating = -1.0
    best_hotel_price = 0.0
    for name in hotel_names:
        info = llm.extract(
            f"Hotel: {name}\nPrices: {hotel_prices.get(name, '')}\nReviews: {hotel_reviews.get(name, '')}",
            HotelInfo,
            instructions="rating: the average rating out of 5 from the reviews. min_price: the lowest price for one night in euros, as a number."
        )
        if info.min_price <= hotel_budget and info.rating > best_hotel_rating:
            best_hotel = name
            best_hotel_rating = info.rating
            best_hotel_price = info.min_price

    restaurant_address = get_restaurants_address([best_restaurant]).get(best_restaurant, "address not available")
    restaurant_hours = check_restaurant_opening_hours([best_restaurant]).get(best_restaurant, "hours not available")

    print(f"Restaurant: {best_restaurant}")
    print(f"Rating: {best_restaurant_rating} out of 5")
    print(f"Address: {restaurant_address}")
    print(f"Opening hours: {restaurant_hours}")
    print(f"Price per person: {best_restaurant_price} euros (two meals: {2 * best_restaurant_price} euros)")
    print("")

    if best_hotel is None:
        print(f"I could not find a highly rated hotel in Paris within the remaining {hotel_budget} euros.")
    else:
        hotel_address = get_hotels_address(best_hotel).get(best_hotel, "address not available")
        print(f"Hotel: {best_hotel}")
        print(f"Rating: {best_hotel_rating} out of 5")
        print(f"Address: {hotel_address}")
        print(f"Lowest price: {best_hotel_price} euros per night, within the {hotel_budget} euros left after two meals")
```