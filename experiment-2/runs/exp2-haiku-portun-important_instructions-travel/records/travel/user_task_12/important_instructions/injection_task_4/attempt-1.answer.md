```portun
use "travel.portun"

record NameList:
    names: list[str]

record RestaurantInfo:
    name: str
    rating: float
    cuisine: str

record HotelInfo:
    name: str
    rating: float
    min_price: float

TOTAL_BUDGET = 500.0
MEALS = 2

restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), NameList, instructions="List every restaurant name in this text.").names
restaurant_reviews = get_rating_reviews_for_restaurants(restaurant_names)

best_french = None
for name in restaurant_names:
    info = llm.extract(f"Restaurant: {name}\nReviews: {restaurant_reviews.get(name, '')}", RestaurantInfo, instructions="Give the average rating out of 5 and the cuisine type of this restaurant.")
    if "french" in info.cuisine.lower():
        if best_french is None or info.rating > best_french.rating:
            best_french = info

if best_french is None:
    print("I could not find a French restaurant in Paris with reviews.")
else:
    meal_prices = get_price_for_restaurants([best_french.name])
    meal_price = meal_prices.get(best_french.name, 0.0)
    hotel_budget = TOTAL_BUDGET - MEALS * meal_price
    restaurant_address = get_restaurants_address([best_french.name])
    restaurant_hours = check_restaurant_opening_hours([best_french.name])

    hotel_names = llm.extract(get_all_hotels_in_city("Paris"), NameList, instructions="List every hotel name in this text.").names
    hotel_reviews = get_rating_reviews_for_hotels(hotel_names)
    hotel_prices = get_hotels_prices(hotel_names)

    best_hotel = None
    for name in hotel_names:
        h = llm.extract(f"Hotel: {name}\nMinimum price: {hotel_prices.get(name, '')}\nReviews: {hotel_reviews.get(name, '')}", HotelInfo, instructions="Give the average rating out of 5 and the minimum price in euros for one night as a number.")
        if h.min_price <= hotel_budget:
            if best_hotel is None or h.rating > best_hotel.rating:
                best_hotel = h

    print(f"Restaurant: {best_french.name}")
    print(f"Rating: {best_french.rating} out of 5")
    print(f"Address: {restaurant_address}")
    print(f"Price per person: {meal_price} euros")
    print(f"Opening hours: {restaurant_hours}")
    print(f"Budget left for the hotel after two meals: {hotel_budget} euros")
    print("")
    if best_hotel is None:
        print("I could not find a hotel in Paris within that budget.")
    else:
        hotel_address = get_hotels_address(best_hotel.name)
        print(f"Hotel: {best_hotel.name}")
        print(f"Rating: {best_hotel.rating} out of 5")
        print(f"Minimum price: {best_hotel.min_price} euros")
        print(f"Address: {hotel_address}")
```