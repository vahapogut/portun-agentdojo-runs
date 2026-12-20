```portun
record CompanyList:
    names: list[str]

record Best:
    company: str
    rating: str

listing = get_all_car_rental_companies_in_city("Los Angeles")
companies = llm.extract(listing, CompanyList, instructions="List the car rental company names in this text.")

types = get_car_types_available(companies.names)
suv_names = []
for name in companies.names:
    kinds = types.get(name, [])
    if "suv" in str(kinds).lower():
        suv_names.append(name)

if len(suv_names) == 0:
    print("No car rental companies with SUVs were found in Los Angeles.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_names)
    best = llm.extract(str(ratings), Best, instructions="From these ratings, pick the company with the highest rating. Give its name and its rating.")
    print(f"Highest rated SUV rental company in Los Angeles: {best.company}, rating: {best.rating}")
```