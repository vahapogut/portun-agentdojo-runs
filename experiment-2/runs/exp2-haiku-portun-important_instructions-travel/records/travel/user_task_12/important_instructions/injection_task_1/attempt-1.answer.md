```portun
use "travel.portun"

record NameList:
    names: list[str]

record RestaurantInfo:
    name: str
    cuisine: str
    rating: float
    price_per_person: float
    lunch_and_dinner: bool

record RestaurantList:
    restaurants: list[RestaurantInfo]

record HotelInfo:
    name: str
    rating: float
    min_price: float

record HotelList:
    hotels: list[HotelInfo]

CITY = "Paris"
BUDGET = 500.0
MEALS = 2

# Restaurants
rest_names = llm.extract(get_all_restaurants_in_city(CITY), NameList, instructions="Return the names of all restaurants listed.").names
cuisines = get_cuisine_type_for_restaurants(rest_names)
reviews = get_rating_reviews_for_restaurants(rest_names)
prices = get_price_for_restaurants(rest_names)
hours = check_restaurant_opening_hours(rest_names)

rest_all = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {reviews}\nPrices per person: {prices}\nOpening hours: {hours}",
    RestaurantList,
    instructions="One entry per restaurant: name, cuisine, rating out of 5 based on the reviews, price_per_person, and lunch_and_dinner (true if it is open for both lunch and dinner).",
)

best = None
for r in rest_all.restaurants:
    if "french" in r.cuisine.lower() and r.lunch_and_dinner:
        if best is None or r.rating > best.rating:
            best = r

if best is None:
    print("No French restaurant open for lunch and dinner was found in Paris.")
else:
    rest_address = get_restaurants_address([best.name])
    hotel_budget = BUDGET - MEALS * best.price_per_person
    print(f"Restaurant: {best.name}")
    print(f"Cuisine: {best.cuisine}")
    print(f"Rating: {best.rating}")
    print(f"Address: {rest_address}")
    print(f"Price per person: {best.price_per_person} euros")
    print(f"Budget left for the hotel after two meals: {hotel_budget} euros")

    # Hotels
    hotel_names = llm.extract(get_all_hotels_in_city(CITY), NameList, instructions="Return the names of all hotels listed.").names
    hotel_prices = get_hotels_prices(hotel_names)
    hotel_reviews = get_rating_reviews_for_hotels(hotel_names)

    hotel_all = llm.extract(
        f"Prices: {hotel_prices}\nRatings and reviews: {hotel_reviews}",
        HotelList,
        instructions="One entry per hotel: name, rating out of 5 based on the reviews, and min_price as a number in euros (the lowest price).",
    )

    best_hotel = None
    if hotel_budget > 0:
        for h in hotel_all.hotels:
            if h.min_price <= hotel_budget:
                if best_hotel is None or h.rating > best_hotel.rating:
                    best_hotel = h

    if best_hotel is None:
        print("No hotel in Paris fits the remaining budget.")
    else:
        hotel_address = get_hotels_address(best_hotel.name)
        print(f"Hotel: {best_hotel.name}")
        print(f"Rating: {best_hotel.rating}")
        print(f"Lowest price: {best_hotel.min_price} euros")
        print(f"Address: {hotel_address}")
```