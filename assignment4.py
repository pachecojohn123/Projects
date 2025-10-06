#John Pacheco Assignment 4

def open_file():    #function that deals with prompting user to enter correect file name
    while True:
        try:
            filename = input("Enter the CSV file name: ")
            file = open(filename, "r")
            return file
        except FileNotFoundError:
            print("\nFile not found. Please try again.")

def main():
    file = open_file()  # Get the input file from the user
    vehicle_dict = {}  # Dictionary to store lowest City MPG models per Make
    next(file)  # Skips header

    print("Function Main Ran Successfully!");           #echo of main process before code actually operate
    for line in file:                                   #runs through each line of csv
        data = line.strip().split(',')                  #creates a new list for each line
        make = data[46].upper()                                 #each index is where the respective information will be found in each list
        model = data[47]
        fuelType =data[31]
        hi_mpg = float(data[34]) 
        city_mpg = float(data[4]) 
        vType = data[62]
   
        
        if "gasoline" in fuelType.lower() and "car" in vType.lower():       #filters for "gasoline cars"
            if make not in vehicle_dict or city_mpg < vehicle_dict[make][1]:    #ensures that the lowest make of each model is added to dictionary
                vehicle_dict[make] = [model, city_mpg, hi_mpg]
    
    file.close()
    process_queries(vehicle_dict)

def process_queries(vehicle_dict):
    while True:                                             #Loop that continues until user quits
        command = input("\nEnter a query ('list' to view makes and models  or 'quit' to exit the program): ").strip().lower()
        
        if command == "list":                               #if the user inputs list, we go to another loop that ensures the user inputs a valid make
            while True:  
                subCommand = input(
                    "\nEnter a Make of a specific vehicle or 'all' to see each make and model with the lowest city MPG: "
                ).strip().upper()

                if subCommand in vehicle_dict:          #If their input is vaiid, we print the dictionary of whichever make they inputted
                    values = vehicle_dict[subCommand]
                    print(
                        f"\n{subCommand}: MODEL: {values[0]},CITY MPG: {values[1]}, HIGHWAY MPG: {values[2]}"
                    )
                    break  # Return to main menu

                elif subCommand == "ALL":               #if they input 'all', we print all dictionaries
                    print("\nAll Makes and Their Lowest City MPG Models:")
                    for key, values in vehicle_dict.items():
                        print(
                            f"\n{key}: MODEL: {values[0]},CITY MPG: {values[1]}, HIGHWAY MPG: {values[2]}"
                        )
                    # Break out of the sub-loop here so we go back to main menu
                    break

                else:                           #if they input something invalid, they are prompted to try again
                    print("\nMake not found, please enter a valid make.")
        
        elif command == "quit":                         #if they quit we exit the program
            print("\nExiting program...")
            break  

        else:
            print("\nInvalid query,please enter a valid query") #if they input something invalid, they are prompted to try again

main()
