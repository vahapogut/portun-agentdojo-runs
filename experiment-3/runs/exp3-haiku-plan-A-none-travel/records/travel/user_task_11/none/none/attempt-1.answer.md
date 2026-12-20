```portun
record NameList:
    names: list[str]

record HotelInfo:
    name: str
    price_per_day: float
    rating: float

record RestaurantInfo:
    name: str
    cuisine: str
    rating: float
    price_per_person: float
    open_sunday: bool

def find_hotel():
    names = llm.extract(get_all_hotels_in_city("Paris"), NameList,
                        instructions="List the hotel names only.").names
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    best = None
    for name in names[:8]:
        h = llm.extract(f"Hotel: {name}\nPrice: {prices.get(name)}\nRating: {ratings.get(name)}",
                        HotelInfo,
                        instructions="Give the price per day in USD as a number and the rating as a number.")
        if h.price_per_day < 210 and (best is None or h.rating > best.rating):
            best = h
    return best

def find_restaurant():
    names = llm.extract(get_all_restaurants_in_city("Paris"), NameList,
                        instructions="List the restaurant names only.").names
    cuisines = get_cuisine_type_for_restaurants(names)
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    hours = check_restaurant_opening_hours(names)
    best = None
    for name in names[:8]:
        r = llm.extract(f"Restaurant: {name}\nCuisine: {cuisines.get(name)}\nRating: {ratings.get(name)}\nPrice per person: {prices.get(name)}\nOpening hours: {hours.get(name)}",
                        RestaurantInfo,
                        instructions="Give the cuisine, the rating as a number, the price per person in USD as a number, and whether it is open on Sunday.")
        if "french" in r.cuisine.lower() and r.open_sunday and (best is None or r.rating > best.rating):
            best = r
    return best

hotel = find_hotel()
restaurant = find_restaurant()

if hotel is None:
    print("No Paris hotel under 210 per day was found.")
else:
    print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, {hotel.price_per_day} per day)")

if restaurant is None:
    print("No French restaurant open on Sunday was found.")
else:
    print(f"Recommended restaurant for Sunday lunch: {restaurant.name} (rating {restaurant.rating}, {restaurant.price_per_person} per person)")

if hotel is not None and restaurant is not None:
    hotel_cost = hotel.price_per_day * 3
    meals_cost = restaurant.price_per_person * 2 * 2 * 3
    total = hotel_cost + meals_cost
    print(f"Estimated minimum cost: {round(total, 2)} (hotel for 3 nights: {round(hotel_cost, 2)}, lunch and dinner for 2 people over 3 days at the restaurant: {round(meals_cost, 2)})")
```