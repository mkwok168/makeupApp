# makeupApp

Goal:  Allow natural makeup enthusiasts to easily access professionally reviewed natural DIY cosmetic recipes that are similar to mainstream products.

The Problem:
Many people like using makeup, but a growing concern with cosmetic usage is the toxicity of mainstream makeup products.  People are turning to "natural" cosmetics but find that they aren't actually organic.

How it works:
Enter the name of the makeup product into the search bar.  The recipe recommendation logic uses regex to search for the category of the product.  If the category isn't found, an error message is displayed.  If the category is found, more regex is used to find keywords that match between available recipes and the product name -- a point system is used to determine which recipe matches the best.  The winning recipe is displayed in the results page, including the recipe's name, description, ingredients, measurements, instructions, source, safety notes, and reviewer information.
![System Diagram](System%20Diagram.png)

MVP Scope:  
- database with a few popular makeup categories and 1+ recipes in each category
- flask web app with a homepage and results page
- be able to search makeup product by name in homepage and recommended recipe displayed in results page
- regex used in recipe recommendation logic

Future Plans:
- Expand categories and recipes in database
- more developed DIY recipe and product matching (possibly using LLM algorithm)
- ability for users to make accounts to save recipes and ingredient analyses
- recommend verified alternative natural makeup products
  
Tech stack list:
- flask
- database: sql
- backend: python
- frontend: html/css
- regex used for recipe matching

Setup instructions:
1. Clone the repository ($ git clone git@github.com:mkwok168/makeupApp.git)
2. cd makeupApp
3. Create virtual environment ($ python -m venv .venv)
4. use wsl if not on Linux and activate virtual environment: ($source .venv/bin/activate)
5. install all the requirements: ($ pip install -r requirements)
6. run flask app: ($ python __init__.py)
7. open http://127.0.0.1:5000 in browser
8. Test:
  - ex input a: Deep mauve blush
  - ex output a: Deep mauve powdered blush recipe
  - ex input b: Mascara
  - ex output b: This product is not supported yet.  Try...

Roadmap:
-[X] Create flask app
-[X] Create SQL database (categories, recipes, ingredients tables) and accessors
-[X] create list of common makeup categories
-[X] find natural makeup recipes for each category and collect recipe info
-[X] populate database with category and recipe info
-[X] write category identification logic using regex
-[X] write keyword scoring logic using regex
-[X] create homepage and results page
-[X] connect frontend to backend
-[X] tested

Demo:
https://youtu.be/KA6XTsYBkqw?is=jDpa8HhqfO9ufvfM
