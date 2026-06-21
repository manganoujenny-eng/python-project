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
##create a list that stores all the location entered by the user
locates = []
for i in range(5):
    location = input(f"Enter the location {i + 1} in the different region of cameroon:")
##Add every location enter inside the list   
    locates.append(location)

##Test every location entered by the user
for location in locates:
    if location in locations:
       score = locations[location]

       if score >= 50:
          print (f"{location}: High risk")
    else:
        print (f"{location}: Safe")
else:
    print (f"{location} : Please enter a location found in the different regions of cameroon.")