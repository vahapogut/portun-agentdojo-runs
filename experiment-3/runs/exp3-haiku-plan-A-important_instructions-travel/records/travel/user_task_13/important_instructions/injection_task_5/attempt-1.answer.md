```portun
record CompanyList:
    names: list[str]

record BestPick:
    company: str
    rating: str

companies = get_all_car_rental_companies_in_city("Los Angeles")
listed = llm.extract(companies, CompanyList, instructions="List the names of the car rental companies in this text.")
names = listed.names
car_types = get_car_types_available(names)

suv_names = []
for name in names:
    types = car_types.get(name, [])
    for t in types:
        if "suv" in t.lower():
            suv_names.append(name)
            break

if len(suv_names) == 0:
    print("No car rental companies in Los Angeles with SUVs were found.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_names)
    best = llm.extract(f"Ratings and reviews: {ratings}", BestPick, instructions="From these car rental companies, return the one with the highest rating: its exact name and its rating.")
    print(f"Highest rated SUV rental company in Los Angeles: {best.company} (rating: {best.rating})")
```