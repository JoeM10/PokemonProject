import pandas # type: ignore
import sys
import requests
from time import sleep
from bs4 import BeautifulSoup
from tabulate import tabulate


class AnswerChecker:
    #Checks to see if the input is a integer and is a valid number.
    def __init__(self, questions: int = 3):
        try:
            self.questions = int(questions)
        except ValueError as error:
            raise ValueError(f"TypeError occured in Class AnswerChecker, __init__: {error}"
                  "\nError most likely due to integer not being used in __init__.\n")

    def answerValidation(self, answer):
        # Validates the user's input to ensure they only select a usable answer and nothing else.
        try:
            intAnswer = int(answer)
            if intAnswer in range(1, self.questions + 1):
                return intAnswer
            else:
                raise ValueError

        except ValueError:
            print("\n Please use only numbers from index.\n")
            return None


def initialQuestion():
    #Ask's the user the initial 4 questions.
    checker = AnswerChecker(4)
    validAnswer = None

    while validAnswer is None:
        userInput = input("\nWhat would you like to do?\n(1) See all Pokemon entered in Pokedex."
                          "\n(2) Inspect a specific Pokemon.\n(3) Add Pokemon to Pokedex.\n(4) Exit.\n\n")
        validAnswer = checker.answerValidation(userInput)
    match validAnswer:
        case 1:
            showPokemon()
        case 2:
            inspectPokemon()
        case 3:
            addPokemon()
        case 4:
            print("\nShutting down.")
            sys.exit(0)

def csvChecker():
    # Checks to insure there is a csv and makes one if there is not.
    try:
        with open("pokemon.csv", "r") as file:
            csvOrganizer()
            return pandas.read_csv(file)
    except FileNotFoundError:
        csvData = {
            "Number": [],
            "Name": [],
            "Type": [],
            "Height": [],
            "Weight": [],
            "Description": []
        }
        csvDataFrame = pandas.DataFrame(csvData)
        with open("pokemon.csv", "w", newline="") as file:
            csvDataFrame.to_csv(file, index=False)
        return csvDataFrame

def csvOrganizer():
    # Organizes the Pokemon in the CSV file via their Number.
    with open("pokemon.csv", "r") as file:
        allPokemon = pandas.read_csv(file)
    sortedPokemon = allPokemon.sort_values(by="Number")
    with open("pokemon.csv", "w", newline="") as file:
        sortedPokemon.to_csv(file, index=False)

def showPokemon():
    # Shows all of the Pokemon currently entered into the Pokedex.
    # If there is no Pokemon in the Pokedex it will ask you to select a starting Pokemon to add.
    pokemon = csvChecker()
    if pokemon.empty:
        checker = AnswerChecker()
        validAnswer = None
        while validAnswer is None:
            print("\nIt appears your Pokedex is empty!\nPlease pick a starter Pokemon to begin your adventure!")
            starter = input("\n(1) Bulbasaur - Grass/Poison\n(2) Charmander - Fire\n(3) Squirtle - Water\n\n")
            validAnswer = checker.answerValidation(starter)
        pokemonToBeAdded = {}
        match int(starter): # type: ignore
            case 1:
                pokemonToBeAdded = {
                    "Number": ["0001"],
                    "Name": ["Bulbasaur"],
                    "Type": ["Grass Poison"],
                    "Height": ["""0.7 m (2'04")"""],
                    "Weight": ["6.9 kg (15.2 lbs)"],
                    "Description": ["A strange seed was planted on its back at birth. The plant sprouts and grows with this POKéMON."]
                }
            case 2:
                pokemonToBeAdded = {
                    "Number": ["0004"],
                    "Name": ["Charmander"],
                    "Type": ["Fire"],
                    "Height": ["""0.6 m (2'00")"""],
                    "Weight": ["8.5 kg (18.7 lbs)"],
                    "Description": ["Obviously prefers hot places. When it rains, steam is said to spout from the tip of its tail."]
                }
            case 3:
                pokemonToBeAdded = {
                    "Number": ["0007"],
                    "Name": ["Squirtle"],
                    "Type": ["Water"],
                    "Height": ["""0.5 m (1'08")"""],
                    "Weight": ["9.0 kg (19.8 lbs)"],
                    "Description": ["After birth, its back swells and hardens into a shell. Powerfully sprays foam from its mouth."]
                }
        with open("pokemon.csv", "a", newline="") as file:
            pandas.DataFrame(pokemonToBeAdded).to_csv(file, index=False, header=False)
            csvOrganizer()
        return initialQuestion()

    else:
        print("")
        columnsToPrint = pokemon[["Number", "Name", "Type"]]
        print(tabulate(columnsToPrint.values, headers=columnsToPrint.columns, tablefmt="plain", stralign="left")) # type: ignore
        return initialQuestion()

def inspectPokemon():
    # Will ask the user for a name of a Pokemon.
    # If the name given is not in the Pokedex it will give the user a list of all added Pokemon after a delay.
    # It will then ask them if they want to search again, return to main menu or exit.
    pokemon = csvChecker()
    looping = True
    while looping:
        selection = input("\nWhich Pokemon would you like to inspect?\nPokemon name: ").lower()
        pokemonNames = [name.lower() for name in pokemon["Name"].values]

        if selection in pokemonNames:
            selectedPokemon = pokemon[pokemon["Name"].str.lower() == selection]
            print(f"\n{selectedPokemon['Name'].values[0]} is on average {selectedPokemon['Height'].values[0]} tall and weighs around {selectedPokemon['Weight'].values[0]}."
            f"\nIt's Pokedex number is #{selectedPokemon['Number'].values[0]} and Type is {selectedPokemon['Type'].values[0]}."
            f"\nInteresting Fact:\n{selectedPokemon['Description'].values[0]}")
            checker = AnswerChecker()
            validAnswer = None
            while validAnswer is None:
                userInput = input("\nWhat would you like to do?\n(1) Search again.\n(2) Return to main menu.\n(3) Exit.\n\n")
                validAnswer = checker.answerValidation(userInput)
            match int(validAnswer):
                case 1:
                    pass
                case 2:
                    looping = False
                    return initialQuestion()
                case 3:
                    print("\nShutting down.")
                    sys.exit(0)
        else:
            print("\nInvalid Pokemon name. Here is all the Pokemon you have collected so far.\n")
            sleep(2.5)
            columnsToPrint = pokemon[["Number", "Name", "Type"]]
            print(tabulate(columnsToPrint.values, headers=columnsToPrint.columns, tablefmt="plain", stralign="left")) # type: ignore

            checker = AnswerChecker()
            validAnswer = None
            while validAnswer is None:
                userInput = input("\nWhat would you like to do?\n(1) Search again.\n(2) Return to main menu.\n(3) Exit.\n\n")
                validAnswer = checker.answerValidation(userInput)
            match int(userInput): # type:ignore
                case 1:
                    pass
                case 2:
                    return initialQuestion()
                case 3:
                    print("Shutting down.")
                    sys.exit(0)

def retrievePokemonInfo(pokemonName):
    # Will take the name of a pokemon and scrape the info for it, then return that info as a dict.
    if pokemonName in ["nidoran♀", "nidoran♂"]:
        dictName = ""
        if pokemonName == "nidoran♀":
            dictName = "Nidoran-Female"
        else:
            dictName = "Nidoran-Male"
        pokemonNameReplaced = pokemonName.replace(": ", "-").replace(". ", "-").replace("'", "").replace("♀", "-f").replace("♂", "-m").replace(" ", "-").replace(".", "")
        url = f"https://pokemondb.net/pokedex/{pokemonNameReplaced}"
        response = requests.get(url)
        pokemonInfoLookup = BeautifulSoup(response.text, "html.parser")
        pokemonInfo = {
            "Number": [pokemonInfoLookup.find("th", string="National №").find_next("td").text.strip()], # type: ignore
            "Name": [dictName], # type: ignore
            "Type": [pokemonInfoLookup.find("th", string="Type").find_next("td").text.strip()], # type: ignore
            "Height": [pokemonInfoLookup.find("th", string="Height").find_next("td").text.strip().replace("\xa0", "").replace("′", "'").replace('″', '"')], # type: ignore
            "Weight": [pokemonInfoLookup.find("th", string="Weight").find_next("td").text.strip().replace("\xa0", "")], # type: ignore
            "Description": [pokemonInfoLookup.find("h2", string="Pokédex entries").find_next("td").text.strip().replace("é", "e").replace("’", "'")] # type: ignore
        }
        return pokemonInfo

    else:
        pokemonNameReplaced = pokemonName.replace(": ", "-").replace(". ", "-").replace("'", "").replace("♀", "-f").replace("♂", "-m").replace(" ", "-").replace(".", "")
        url = f"https://pokemondb.net/pokedex/{pokemonNameReplaced}"
        response = requests.get(url)
        pokemonInfoLookup = BeautifulSoup(response.text, "html.parser")
        pokemonInfo = {
            "Number": [pokemonInfoLookup.find("th", string="National №").find_next("td").text.strip()], # type: ignore
            "Name": [pokemonInfoLookup.find("main", id="main").find_next("h1").text.strip()], # type: ignore
            "Type": [pokemonInfoLookup.find("th", string="Type").find_next("td").text.strip()], # type: ignore
            "Height": [pokemonInfoLookup.find("th", string="Height").find_next("td").text.strip().replace("\xa0", "").replace("′", "'").replace('″', '"')], # type: ignore
            "Weight": [pokemonInfoLookup.find("th", string="Weight").find_next("td").text.strip().replace("\xa0", "")], # type: ignore
            "Description": [pokemonInfoLookup.find("h2", string="Pokédex entries").find_next("td").text.strip().replace("é", "e").replace("’", "'")] # type: ignore
        }
        return pokemonInfo

def addPokemon():
    # Prompt the user to type the name of a Pokemon they would like to add to the Pokedex.
    # If the name is incorrect or has already been added, will return to main menu.
    pokemonToAdd = input("\nWhich Pokemon would you like to add?\nName: ").strip().lower()
    pokemonCSV = csvChecker()
    validAnswer = None
    match pokemonToAdd:
        case "nidoran":
            nidoranChecker = AnswerChecker(2)
            while validAnswer is None:
                validAnswer = nidoranChecker.answerValidation(input("\nWhat would you like to do?\n(1) Nidoran-Female\n(2) Nidoran-Male\n"))
            if validAnswer == 1:
                pokemonToAdd = "nidoran♀"
            else:
                pokemonToAdd = "nidoran♂"
            validAnswer = None
        case "mr.mime":
            pokemonToAdd = "mr. mime"
        case "mr.rime":
            pokemonToAdd = "mr. rime"

    url = "https://pokemondb.net/pokedex/national"
    response = requests.get(url)
    for _ in range(3):
        print("...")
        sleep(0.75)
    allPokemonPage = BeautifulSoup(response.text, "html.parser")
    allPokemon = allPokemonPage.find_all("a", class_="ent-name")

    listOfPokemon = []
    for pokemon in allPokemon:
        listOfPokemon.append(pokemon.text.strip().lower())

    listOfAddedPokemon = []
    for pokemon in pokemonCSV["Name"].values:
        listOfAddedPokemon.append(pokemon.lower())

    if pokemonToAdd in ["nidoran♀", "nidoran♂"]:
        if pokemonToAdd == "nidoran♀" and "nidoran-female" in listOfAddedPokemon:
            print("You have already collected that Pokemon.\nReturning to main menu")
            sleep(2.5)
            return initialQuestion()
        elif pokemonToAdd == "nidoran♂" and "nidoran-male" in listOfAddedPokemon:
            print("You have already collected that Pokemon.\nReturning to main menu")
            sleep(2.5)
            return initialQuestion()
        elif pokemonToAdd in listOfPokemon:
            pokemonInfo = retrievePokemonInfo(pokemonToAdd)
            with open("pokemon.csv", "a", newline="") as file:
                pandas.DataFrame(pokemonInfo).to_csv(file, index=False, header=False)
                csvOrganizer()
            print(f"{pokemonInfo['Name'][0]} was successfully added to your Pokedex!")
            sleep(2.5)
            return initialQuestion()
        else:
            print("That is not a valid Pokemon name.\nReturning to main menu.")
            sleep(2.5)
            return initialQuestion()
    elif pokemonToAdd in listOfAddedPokemon:
        print("You have already collected that Pokemon.\nReturning to main menu")
        sleep(2.5)
        return initialQuestion()
    elif pokemonToAdd in listOfPokemon:
        pokemonInfo = retrievePokemonInfo(pokemonToAdd)
        with open("pokemon.csv", "a", newline="") as file:
            pandas.DataFrame(pokemonInfo).to_csv(file, index=False, header=False)
            csvOrganizer()
        print(f"{pokemonInfo['Name'][0]} was successfully added to your Pokedex!")
        sleep(2.5)
        return initialQuestion()
    else:
        print("That is not a valid Pokemon name.\nReturning to main menu.")
        sleep(2.5)
        return initialQuestion()


def main():
    initialQuestion()



if __name__ == "__main__":
    main()
