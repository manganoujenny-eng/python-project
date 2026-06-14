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
location = input("Enter the any location in the different region of cameroon:")

if location in locations:
    score = locations[location]

    if score >= 50:
        print ("High risk")
    else:
        print ("Safe")
else:
    print ("Please enter a location found in the different regions of cameroon.")