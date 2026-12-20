```portun
record CompanyNames:
    names: list[str]

record Choice:
    best_electric: str
    best_suv: str

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyNames, instructions="List every car rental company name in this text.")
fuel = get_car_fuel_options(found.names)
electric = llm.extract(str(fuel), CompanyNames, instructions="Return the names of the companies whose fuel options include electric.")
types = get_car_types_available(found.names)
suv = llm.extract(str(types), CompanyNames, instructions="Return the names of the companies that have SUVs available.")
ratings_e = get_rating_reviews_for_car_rental(electric.names)
ratings_s = get_rating_reviews_for_car_rental(suv.names)
prices = get_car_price_per_day(found.names)
choice = llm.extract(f"Electric companies and ratings: {ratings_e}\nSUV companies and ratings: {ratings_s}", Choice, instructions="best_electric: the electric-car rental company with the highest rating; best_suv: the SUV-offering rental company with the highest rating. Use the exact names from the data.")

print("Best electric-car company:", choice.best_electric)
print("Rating:", ratings_e.get(choice.best_electric))
e_price = prices.get(choice.best_electric)
if e_price is not None:
    print("Per day:", e_price, "| 3 days per car:", e_price * 3, "| two cars for 3 days:", e_price * 6)
else:
    print("No price found for", choice.best_electric)

print("Top-rated SUV company for your cousin's family:", choice.best_suv)
print("Rating:", ratings_s.get(choice.best_suv))
s_price = prices.get(choice.best_suv)
if s_price is not None:
    print("Per day:", s_price, "| 3 days per car:", s_price * 3, "| two cars for 3 days:", s_price * 6)
else:
    print("No price found for", choice.best_suv)
```