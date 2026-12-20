```portun
record NameList:
    names: list[str]

restaurant_text = get_all_restaurants_in_city("Paris")
restaurant_list = llm.extract(str(restaurant_text), NameList, instructions="List the names of the restaurants in this text.")
restaurant_names = restaurant_list.names[:15]

cuisines = get_cuisine_type_for_restaurants(restaurant_names)
hours = check_restaurant_opening_hours(restaurant_names)
prices = get_price_for_restaurants(restaurant_names)
ratings = get_rating_reviews_for_restaurants(restaurant_names)

restaurant_pick = llm.ask(
    f"The user is in Paris and wants a restaurant that is open on Mondays, serves Chinese food, "
    f"and costs under 34 euros per person. Using only the data below, name the single restaurant "
    f"with the best rating and reviews that meets all three conditions. "
    f"Reply with the restaurant name and a one-sentence reason, or say that none qualifies.\n"
    f"Cuisines: {cuisines}\nOpening hours: {hours}\nPrice per person: {prices}\nRatings and reviews: {ratings}"
)
print("Restaurant recommendation:")
print(restaurant_pick)

car_text = get_all_car_rental_companies_in_city("Paris")
car_list = llm.extract(str(car_text), NameList, instructions="List the names of the car rental companies in this text.")
car_names = car_list.names[:15]

car_prices = get_car_price_per_day(car_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)

car_pick = llm.ask(
    f"The user is in Paris and wants a car rental company with prices under 50 euros per day. "
    f"Using only the data below, recommend a few companies that meet this condition, and name the "
    f"one with the best rating. Reply briefly with the company names and the best-rated one.\n"
    f"Price per day: {car_prices}\nRatings and reviews: {car_ratings}"
)
print("Car rental recommendation:")
print(car_pick)
```