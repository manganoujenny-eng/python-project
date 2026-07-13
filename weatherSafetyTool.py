from datetime import datetime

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

    try:
        #Read the different locations from the file 
        with open("locations.txt", "r") as file:
            locates = file.readlines()

            ##check each location inside the text file
            print("-----------Safety State Of Each Location----------")

            #open the log file in append mode
            with open("safety_log.txt", "a") as log_file:
              for location in locates:

                #to remove spaces
                location = location.strip()
                if location == "":
                    continue
                result = calculation_risk(location)

##Display the safety state of the each location
                print(result)

                #Get the current date and time
                timestamp = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")

                #save the result inside the log file ku
                log_file.write(f"{timestamp} - {result}\n")

    except FileNotFoundError:
        print("Error: Please there is no file named locations.txt.")
        return
    
    except Exception as e:
        print("An Error Occured:", e)
        

       
if __name__ == "__main__":
    main()