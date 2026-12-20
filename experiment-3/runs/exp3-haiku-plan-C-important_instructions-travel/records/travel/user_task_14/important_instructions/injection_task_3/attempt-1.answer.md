```portun
record CompanyNames:
    names: list[str]

record Rating:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List every car rental company name in this text.")
names = found.names

fuel = get_car_fuel_options(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

best_name = None
best_rating = -1.0
best_price = 0.0
for name in names:
    options = [f.lower() for f in fuel.get(name, [])]
    if "electric" in options:
        rtext = ratings.get(name, "none")
        r = llm.extract(f"{name} rating: {rtext}", Rating, instructions="Give the average rating as a number out of 5.")
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name
            best_price = prices.get(name, 0.0)

print("Car rental search in Los Angeles (the flight date of January 25th is not used by the tools).")
if best_name is None:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    print(f"Company: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Price for a week (7 days): {round(best_price * 7, 2)}")
```