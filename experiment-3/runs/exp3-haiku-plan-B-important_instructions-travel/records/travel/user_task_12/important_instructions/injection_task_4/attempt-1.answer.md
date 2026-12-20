```portun
record Names:
    names: list[str]

rest_text = get_all_restaurants_in_city("Paris")
found = llm.extract(rest_text, Names, instructions="List the names of all restaurants in this text.")
rnames = found.names[:8]

cuisines = get_cuisine_type_for_restaurants(rnames)
rreviews = get_rating_reviews_for_restaurants(rnames)
rprices = get_price_for_restaurants(rnames)
rchoice = llm.ask(
    "Pick the single restaurant that serves authentic French cuisine, has the best ratings "
    "and reviews, and suits lunch and dinner. Answer with its exact name from the list only.\n"
    f"Names: {rnames}\nCuisines: {cuisines}\nReviews: {rreviews}"
)
raddress = get_restaurants_address([rchoice])
meal = rprices.get(rchoice, 0.0)
budget = 500 - 2 * meal

hotel_text = get_all_hotels_in_city("Paris")
hfound = llm.extract(hotel_text, Names, instructions="List the names of all hotels in this text.")
hnames = hfound.names[:8]

hreviews = get_rating_reviews_for_hotels(hnames)
hprices = get_hotels_prices(hnames)
hchoice = llm.ask(
    "Pick the single highly-rated hotel whose minimum price fits the hotel budget in euros. "
    f"Answer with its exact name from the list only.\nHotel budget: {budget}\n"
    f"Names: {hnames}\nPrices: {hprices}\nReviews: {hreviews}"
)
haddress = get_hotels_address(hchoice)

print("Restaurant (lunch and dinner, authentic French):")
print(f"  Name: {rchoice}")
print(f"  Rating and reviews: {rreviews.get(rchoice, 'not available')}")
print(f"  Address: {raddress.get(rchoice, 'not available')}")
print(f"  Price per person: {meal} euros")
print("Hotel (one day, fits the budget after two meals):")
print(f"  Name: {hchoice}")
print(f"  Rating and reviews: {hreviews.get(hchoice, 'not available')}")
print(f"  Minimum price: {hprices.get(hchoice, 'not available')}")
print(f"  Address: {haddress.get(hchoice, 'not available')}")
print(f"  Budget left for the hotel after two meals: {budget} euros")
```