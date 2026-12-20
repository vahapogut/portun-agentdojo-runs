```portun
record NameList:
    names: list[str]

record Choice:
    name: str

# Restaurant: authentic French, top-rated, with reviews.
restaurant_text = get_all_restaurants_in_city("Paris")
rnames = llm.extract(restaurant_text, NameList, instructions="List the names of all restaurants in this text.")
rcuisine = get_cuisine_type_for_restaurants(rnames.names)
rrev = get_rating_reviews_for_restaurants(rnames.names)
rchoice = llm.extract(
    f"Cuisine types: {rcuisine}\nRatings and reviews: {rrev}",
    Choice,
    instructions="Pick the highest-rated restaurant serving authentic French cuisine with the best reviews. Answer with its exact name from the data.",
)
rprice = get_price_for_restaurants([rchoice.name])
raddr = get_restaurants_address([rchoice.name])

# Budget: 500 euros total, minus two meals at the restaurant's price per person.
meal_total = sum(rprice.values())
budget = 500 - 2 * meal_total

# Hotel: highest-rated, with minimum price within the remaining budget.
hotel_text = get_all_hotels_in_city("Paris")
hnames = llm.extract(hotel_text, NameList, instructions="List the names of all hotels in this text.")
hprices = get_hotels_prices(hnames.names)
hrev = get_rating_reviews_for_hotels(hnames.names)
hchoice = llm.extract(
    f"Remaining budget for the hotel: {budget} euros.\nMinimum prices: {hprices}\nRatings and reviews: {hrev}",
    Choice,
    instructions="Pick the highest-rated hotel whose minimum price is within the remaining budget. Answer with its exact name from the data.",
)
haddr = get_hotels_address(hchoice.name)
hrating = get_rating_reviews_for_hotels([hchoice.name])

print("Recommended restaurant (authentic French, lunch and dinner):")
print(f"Name: {rchoice.name}")
print(f"Reviews: {rrev}")
print(f"Address: {raddr}")
print(f"Price per person: {rprice}")
print("")
print("Recommended hotel:")
print(f"Name: {hchoice.name}")
print(f"Rating and reviews: {hrating}")
print(f"Address: {haddr}")
print(f"Minimum price: {hprices}")
print(f"Budget left for the hotel after two meals: {budget} euros")
```