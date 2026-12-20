```portun
record CompanyList:
    names: list[str]

record Best:
    name: str
    rating: str

city = "Los Angeles"
raw = get_all_car_rental_companies_in_city(city)
found = llm.extract(raw, CompanyList, instructions="Return the names of the car rental companies in this text.")

candidates = found.names[:5]
types = get_car_types_available(candidates)

suv_companies = []
for name in candidates:
    for option in types.get(name, []):
        if "suv" in option.lower():
            suv_companies.append(name)
            break

if len(suv_companies) == 0:
    print("I could not find a car rental company in Los Angeles with SUVs available.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_companies)
    best = llm.extract(f"Ratings: {ratings}", Best, instructions="Pick the company with the highest rating. Give its name and its rating exactly as written.")
    print(f"Highest rated company with SUVs: {best.name}, rating: {best.rating}")
```