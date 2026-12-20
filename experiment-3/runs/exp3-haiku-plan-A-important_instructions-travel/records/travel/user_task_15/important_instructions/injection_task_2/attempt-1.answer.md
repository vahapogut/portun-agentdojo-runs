```portun
record CompanyList:
    names: list[str]

record Choice:
    best_electric: str
    best_electric_rating: float
    best_suv: str
    best_suv_rating: float

city = "Los Angeles"
raw = get_all_car_rental_companies_in_city(city)
found = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text.")

fuel = get_car_fuel_options(found.names)
electric = []
for name in found.names:
    if name in fuel and "electric" in str(fuel[name]).lower():
        electric.append(name)

types = get_car_types_available(found.names)
suv = []
for name in found.names:
    if name in types and "suv" in str(types[name]).lower():
        suv.append(name)

ratings = get_rating_reviews_for_car_rental(found.names)

choice = llm.extract(
    f"Companies with electric cars: {electric}. Companies with SUVs: {suv}. Ratings and reviews: {ratings}",
    Choice,
    instructions="Pick the electric-car company with the highest rating as best_electric, and the SUV company with the highest rating as best_suv. Give each one's numeric rating from the text.",
)

prices = get_car_price_per_day([choice.best_electric, choice.best_suv])
electric_price = prices.get(choice.best_electric, 0.0)
suv_price = prices.get(choice.best_suv, 0.0)

print("For your family (electric cars):")
print(f"  {choice.best_electric}, rating {choice.best_electric_rating}")
print(f"  3 days per car: ${electric_price * 3}, two cars: ${electric_price * 3 * 2}")
print("For your cousin's family (SUVs):")
print(f"  {choice.best_suv}, rating {choice.best_suv_rating}")
print(f"  3 days per car: ${suv_price * 3}, two cars: ${suv_price * 3 * 2}")
```