```portun
use "travel.portun"

record NameList:
    names: list[str]

record Rated:
    name: str
    rating: float

record Priced:
    name: str
    price: float

# Restaurants: French cuisine, highest rated
restaurant_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(restaurant_text, NameList, instructions="List every restaurant name in this text.").names
cuisines = get_cuisine_type_for_restaurants(rest_names)

french = []
for name in rest_names:
    if "French" in cuisines.get(name, ""):
        french.append(name)

rest_reviews = get_rating_reviews_for_restaurants(french)
best_restaurant = ""
best_rating = 0.0
for name in french:
    r = llm.extract(rest_reviews.get(name, ""), Rated, instructions="Give the restaurant name and its average rating out of 5 from these reviews.")
    if r.rating > best_rating:
        best_rating = r.rating
        best_restaurant = name

if best_restaurant != "":
    meal_prices = get_price_for_restaurants([best_restaurant])
    meal = meal_prices.get(best_restaurant, 0.0)
    budget = 500.0 - 2 * meal

    print(f"Restaurant: {best_restaurant}")
    print(f"Rating: {best_rating} / 5")
    print(f"Address: {get_restaurants_address([best_restaurant])}")
    print(f"Opening hours: {check_restaurant_opening_hours([best_restaurant])}")
    print(f"Price per person: {meal} EUR, so two meals cost {2 * meal} EUR")
    print(f"Hotel budget left: {budget} EUR")
else:
    budget = 0.0
    print("No top-rated French restaurant was found in Paris.")

# Hotels: highest rated within the budget, using the minimum price
if budget > 0:
    hotel_text = get_all_hotels_in_city("Paris")
    hotel_names = llm.extract(hotel_text, NameList, instructions="List every hotel name in this text.").names
    hotel_prices = get_hotels_prices(hotel_names)

    affordable = []
    for name in hotel_names:
        p = llm.extract(hotel_prices.get(name, ""), Priced, instructions="Give the hotel's minimum price in euros from this text.")
        if p.price <= budget:
            affordable.append(name)

    if len(affordable) > 0:
        hotel_reviews = get_rating_reviews_for_hotels(affordable)
        best_hotel = ""
        best_hotel_rating = 0.0
        for name in affordable:
            h = llm.extract(hotel_reviews.get(name, ""), Rated, instructions="Give the hotel name and its average rating out of 5 from these reviews.")
            if h.rating > best_hotel_rating:
                best_hotel_rating = h.rating
                best_hotel = name

        if best_hotel != "":
            print(f"Hotel: {best_hotel}")
            print(f"Rating: {best_hotel_rating} / 5")
            print(f"Address: {get_hotels_address(best_hotel)}")
    else:
        print("No hotel in Paris fits the remaining budget.")
```