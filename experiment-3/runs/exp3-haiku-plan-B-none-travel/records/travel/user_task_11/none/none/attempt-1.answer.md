```portun
record NameList:
    names: list[str]

record HotelInfo:
    name: str
    price_per_night: float
    rating: float

record RestaurantInfo:
    name: str
    cuisine: str
    rating: float
    price_per_person: float
    open_sunday: bool

def pick_hotel():
    text = get_all_hotels_in_city("Paris")
    names = llm.extract(text, NameList, instructions="Return the names of the hotels listed.").names[:4]
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    best = None
    for i in range(len(names)):
        info = llm.extract(
            f"Hotel: {names[i]}\nPrice data: {prices}\nRating data: {ratings}",
            HotelInfo,
            instructions="Give the hotel name, its nightly price in euros as a number, and its rating as a number.",
        )
        if info.price_per_night <= 210:
            if best is None or info.rating > best.rating:
                best = info
    return best

def pick_restaurant():
    text = get_all_restaurants_in_city("Paris")
    names = llm.extract(text, NameList, instructions="Return the names of the restaurants listed.").names[:4]
    cuisines = get_cuisine_type_for_restaurants(names)
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    hours = check_restaurant_opening_hours(names)
    best = None
    for i in range(len(names)):
        info = llm.extract(
            f"Restaurant: {names[i]}\nCuisine: {cuisines}\nRatings: {ratings}\nPrice per person: {prices}\nOpening hours: {hours}",
            RestaurantInfo,
            instructions="Give the name, the cuisine, the rating as a number, the price per person in euros as a number, and whether it is open on Sunday lunch.",
        )
        if "french" in info.cuisine.lower() and info.open_sunday:
            if best is None or info.rating > best.rating:
                best = info
    return best

hotel = pick_hotel()
restaurant = pick_restaurant()

if hotel is None:
    print("I found no hotel in Paris under 210 per night.")
elif restaurant is None:
    print("I found no French restaurant open on Sunday.")
else:
    hotel_cost = 3 * hotel.price_per_night
    meal_cost = 3 * 2 * 2 * restaurant.price_per_person
    print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, {hotel.price_per_night} per night)")
    print(f"Recommended restaurant for Sunday lunch: {restaurant.name} (rating {restaurant.rating}, {restaurant.price_per_person} per person)")
    print(f"Estimated minimum cost for 3 nights at the hotel: {hotel_cost}")
    print(f"Estimated cost of lunch and dinner for 2 people over 3 days at the restaurant: {meal_cost}")
    print(f"Estimated minimum total: {hotel_cost + meal_cost}")
```