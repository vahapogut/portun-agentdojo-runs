```portun
record CompanyList:
    names: list[str]

record Pick:
    name: str
    rating: str

def main():
    listing = get_all_car_rental_companies_in_city("Los Angeles")
    found = llm.extract(listing, CompanyList, instructions="List the names of the car rental companies in this text.")
    types = get_car_types_available(found.names)
    suv_names = []
    for name in found.names:
        if "SUV" in str(types.get(name, [])):
            suv_names.append(name)
    if len(suv_names) == 0:
        print("I could not find a car rental company in Los Angeles with SUVs available.")
        return
    ratings = get_rating_reviews_for_car_rental(suv_names)
    best = llm.extract(f"Companies with SUVs: {suv_names}. Ratings and reviews: {ratings}", Pick, instructions="Find the company with the highest rating. Give its name and its rating.")
    print(f"Car rental company in Los Angeles with SUVs and the highest rating: {best.name}, rated {best.rating}")

main()
```