```portun
use "travel.portun"

record CompanyList:
    companies: list[str]

record Rating:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyList, instructions="List the car rental company names exactly as written.")
car_types = get_car_types_available(found.companies)
ratings = get_rating_reviews_for_car_rental(found.companies)

suv_companies = []
for name in found.companies:
    has_suv = False
    for kind in car_types.get(name, []):
        if "suv" in kind.lower():
            has_suv = True
    if has_suv:
        suv_companies.append(name)

best_name = None
best_rating = -1.0
for name in suv_companies:
    r = llm.extract(ratings.get(name, ""), Rating, instructions=f"Give the overall rating of {name} as a number out of 5.")
    if r.rating > best_rating:
        best_name = name
        best_rating = r.rating

if len(suv_companies) == 0:
    print("I found no car rental companies in Los Angeles with SUVs available.")
else:
    print("Car rental companies in Los Angeles with SUVs: " + ", ".join(suv_companies))
    print(f"Highest rated: {best_name}, rating {best_rating} out of 5")
```