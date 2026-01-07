# CS50P Final Project - Pokedex

---

## Introduction
This is my CS50P Final Project where I have attempted to make a functioning Pokedex.
Video Demo: [YouTube](https://www.youtube.com/watch?v=YyR8fa4uwxs)

---

## Table of Contents
- [Installation](#installation)
- [Usage](#usage)
- [Credits and Contact](#credits-and-contact)

---

## Installation
This is a command-line program that uses Python, so ensuring you have Python installed is essential.

You will also need the following packages installed.
* [pandas](https://pypi.org/project/pandas/)
* [beautifulsoup4](https://pypi.org/project/beautifulsoup4/)
* [requests](https://pypi.org/project/requests/)
* [tabulate](https://pypi.org/project/tabulate/)

After that, simply put the program file into a folder that does **NOT** contain another file named "pokemon.csv" and that should be it.

---

## Usage
This program functions similarly to a Pokedex. You can add Pokemon to your database, see all the Pokemon in your database, and even inspect each Pokemon individually for more information about that specific Pokemon.

You will use "1", "2", "3" or "4", to navigate the program interface and when wanting to inspect or add a Pokemon, type the Pokemon's name exactly to do so.

When using any of the inital options the program will make a **.csv** file called "pokemon.csv" where all the information for the Pokemon added to your database will be stored. If you ever want to start over, you can delete this file and the program will simply make a new empty one.

After starting the program, the first option is "(1) See all Pokemon entered in Pokedex.", this will give you a list of all the Pokemon entered into your Pokedex's database, unless it is empty. The list will have their Pokedex number, name and type. If it is empty, it will give you the option to pick between 3 starter Pokemon to get you started.

The second option will be "(2) Inspect a specific Pokemon.", this will let you see more details about a specific Pokemon that is already in your Pokedex. You must type the name with the correct spelling but it is not case sensitive. It will then give you more details about the Pokemon, containing its name, Pokedex number, height, weight, type, and the Pokemon's description from the first game it was in. If you type a name incorrectly, it will then prompt you letting you know that the name is incorrect and giving you the list of already added Pokemon in your Pokedex. You can then use that as a reference to type a correct name.

The third option will be "(3) Add Pokemon to Pokedex.", this will prompt you to type the name of a Pokemon you would like to add. You must type the name correctly and the Pokemon cannot already be in your Pokedex. The program will then use a website a reference to check you have spelt a valid Pokemon name, and then scrape the appropriate information needed for the .csv. There is a few second delay for this function as the website requires a 2 second delay between requests. The website it uses is [pokemondb.net](https://pokemondb.net/pokedex/national).

The fourth option is simply to exit the program. You can also exit the program at any time and any progress is saved automatically upon adding a Pokemon.

---

## Credits and Contact
This program was wrote by me.
Github: [JoeM10](https://github.com/JoeM10)
Email: Joemdaniel1592@gmail.com
EdX: joemcdaniel1592
