##Dictionary Datatype
locations = {
    "Buea":40, "Bamenda":70,
    "Douala":60,"Baffoussam":35,
    "Ngoaundere":78, "Bertoua":90,
    "Ebolowa":24,"Yaounde":10,
    "Maroua":56,"Garoua":67  
}
#Function that helps to determined the safety status of the different locations
def get_safety_status(score: int) -> str:
        if score >= 70:
            return( "High Risk")       
        elif score >= 50:
            return( "Medium risk")
        else:
            return("Low Risk")
  #calculate the risk of each location entered
def calculation_risk(location: str) -> str:
    if location in locations:
        score = locations[location]
        status = get_safety_status(score)
        return f"{location}: {status}  with a risk score of {score}"
    else:
        return f"{location} : Location Not Found! Enter a location found in the different region of cameroon." 
# Main function
def main():
##create a list that stores all the location entered by the user
    locates = []
    for i in range(5):
        userInput = input(f"Enter the location {i + 1} in the different region of cameroon:")
##Add every location enter inside the list   
        locates.append(userInput)

##check each location entered by the user
    print("-----------Safety State Of Each Location----------")
    for location in locates:
       result = calculation_risk(location)
##Display the safety state of the each location
       print(result)
       
if __name__ == "__main__":
    main()