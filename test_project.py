import sys
import pandas
import os
import project
import requests
from project import csvChecker, retrievePokemonInfo, csvOrganizer #type:ignore
from pytest import raises
from time import sleep


def main():
    test_csvChecker()
    test_retrievePokemonInfo()
    test_csvOrganizer()


def test_csvChecker():
    if os.path.exists("pokemon.csv"):
        os.remove("pokemon.csv")

    checker = csvChecker()

    assert os.path.exists("pokemon.csv")
    assert isinstance(checker, pandas.DataFrame)

    if os.path.exists("pokemon.csv"):
        os.remove("pokemon.csv")

def test_retrievePokemonInfo():
    # The website requires a 2 second delay between requests
    with raises(AttributeError):
        retrievePokemonInfo("Testtt")
    sleep(2)
    with raises(AttributeError):
        retrievePokemonInfo(123)
    sleep(2)
    with raises(AttributeError):
        retrievePokemonInfo("bulbersur")
    sleep(2)
    testInfo = retrievePokemonInfo("bulbasaur")
    assert isinstance(testInfo, dict)

def mockDataMaker():
    # Makes a file with out of order data.
    if os.path.exists("pokemon.csv"):
        os.remove("pokemon.csv")

    checker = csvChecker()

    mockData = {
                    "Number": ["0004", "0007", "0001"],
                    "Name": ["Charmander", "Squirtle", "Bulbasaur"],
                    "Type": ["Fire", "Water", "Grass Poison"],
                    "Height": ["""0.6 m (2'00")""", """0.5 m (1'08")""", """0.7 m (2'04")"""],
                    "Weight": ["8.5 kg (18.7 lbs)", "9.0 kg (19.8 lbs)", "6.9 kg (15.2 lbs)"],
                    "Description": ["Obviously prefers hot places. When it rains, steam is said to spout from the tip of its tail.",
                                    "After birth, its back swells and hardens into a shell. Powerfully sprays foam from its mouth.",
                                    "A strange seed was planted on its back at birth. The plant sprouts and grows with this POKéMON."]
                }

    with open("pokemon.csv", "a", newline="") as file:
        pandas.DataFrame(mockData).to_csv(file, index=False, header=False)


def test_csvOrganizer():
    # Tests to make sure they are in order.
    mockDataMaker()
    csvOrganizer()
    sortedData = pandas.read_csv("pokemon.csv")
    assert sortedData.iloc[0]["Number"] == 1
    assert sortedData.iloc[1]["Number"] == 4
    assert sortedData.iloc[2]["Number"] == 7

    # Tests to ensure the file stays sorted.
    mockDataMaker()
    csvOrganizer()
    sortedDataBefore = pandas.read_csv("pokemon.csv")
    csvOrganizer()
    sortedDataAfter = pandas.read_csv("pokemon.csv")
    assert sortedDataBefore.iloc[0]["Number"] == sortedDataAfter.iloc[0]["Number"]
    assert sortedDataBefore.iloc[1]["Number"] == sortedDataAfter.iloc[1]["Number"]
    assert sortedDataBefore.iloc[2]["Number"] == sortedDataAfter.iloc[2]["Number"]

    # Tests to make sure another entry gets properly sorted.
    mockData = {
            "Number": ["0003"],
            "Name": ["Venusaur"],
            "Type": ["Grass Poison"],
            "Height": ["""2.0m (6'07"")"""],
            "Weight": ["100.0kg (220.5lbs)"],
            "Description": ["The plant blooms when it is absorbing solar energy. It stays on the move to seek sunlight."]
        }

    with open("pokemon.csv", "a", newline="") as file:
        pandas.DataFrame(mockData).to_csv(file, index=False, header=False)

    csvOrganizer()
    sortedData = pandas.read_csv("pokemon.csv")
    assert sortedData.iloc[0]["Number"] == 1
    assert sortedData.iloc[1]["Number"] == 3
    assert sortedData.iloc[2]["Number"] == 4
    assert sortedData.iloc[3]["Number"] == 7


    if os.path.exists("pokemon.csv"):
        os.remove("pokemon.csv")

if __name__ == "__main__":
    main()
