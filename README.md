# Python projects

Programs I wrote while learning Python, from small command-line tools to Flask web apps.
Each folder is a separate project you can run on its own.

## Web apps (Flask)

| Project | What it does |
|---|---|
| [Arcade](Arcade) | Browser game hub with Rock, Paper, Scissors and a number-guessing game |
| [Weather App](Weather%20App) | Shows current weather from WeatherAPI (needs your own API key in a `.env` file) |

## Command-line programs

| Project | What it practices |
|---|---|
| [Bank Details](Bank%20Details) | Classes: bank accounts and account lookup |
| [Budget App](Budget%20App) | Budget categories, deposits and withdrawals |
| [Ceaser Cipher](Ceaser%20Cipher) | Encrypting and decrypting text with a Caesar cipher |
| [Discount Calculator](Discount%20Calculator) | Abstract classes: discount strategies for products and user tiers |
| [Email Simulator](Email%20Simulator) | Classes: users, emails and an inbox |
| [Game Char Stat](Game%20Char%20Stat) | A game character with stats |
| [Media Catalogue](Media%20Catalogue) | Inheritance and custom exceptions: movies and TV series |
| [Medical Data Validator](Medical%20Data%20Validator) | Validating patient records and reporting invalid fields |
| [MusicInventory](MusicInventory) | Classes: musical instruments with facts |
| [Number Pattern Generator](Number%20Pattern%20Generator) | Loops: generating number patterns |
| [Planet Class](Planet%20Class) | Classes: modelling planets |
| [Player Interface](Player%20Interface) | Abstract base classes: players and pawns |
| [Polygon Area Calculator](Polygon%20Area%20Calculator) | Classes: rectangle area and perimeter |
| [RPG evaluate](RPG%20evaluate) | Creating and validating an RPG character |
| [Salary Tracker](Salary%20Tracker) | Properties: employees, levels and salary updates |
| [Task tracker](Task%20tracker) | Adding and updating tasks with a status |
| [User Configuration Manager](User%20Configuration%20Manager) | Dictionaries: adding, updating and deleting settings |

## Running a project

```bash
cd "Budget App"
python BudgetApp.py
```

For the Flask apps, install the requirements first:

```bash
cd Arcade
pip install -r requirements.txt
python app.py
```
