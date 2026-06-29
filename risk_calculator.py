##Dictionary Datatype
locations = {
    "Buea":40,
    "Bamenda":70,
    "Douala":60,
    "Baffoussam":35,
    "Ngoaundere":78,
    "Bertoua":90,
    "Ebolowa":24,
    "Yaounde":10,
    "Maroua":56,
    "Garoua":67
}
#Function that helps to determined the safety status of the different locations
def get_safety_status(locationName: str) -> str:
    if locationName in locations:
        score = locations[locationName]

        if score >= 50:
            print( "High Risk")       
        else:
            print( "Safe")
    else:
        print("Enter a location found in the different region of cameroon")

# Main function
def main():
##create a list that stores all the location entered by the user
    locates = []
    for i in range(5):
        location = input(f"Enter the location {i + 1} in the different region of cameroon:")
##Add every location enter inside the list   
        locates.append(location)

##check each location entered by the user
    for location in locates:
       status = get_safety_status(location)
##Display the safety state of the each location
       print(f"{location}: {status}")
       
if __name__ == "__main__":
    main()