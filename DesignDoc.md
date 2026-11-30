Many people like using makeup, but a growing concern with cosmetic usage is the toxicity of mainstream makeup products.  People are turning to "natural" cosmetics but find that they aren't actually organic.

I'm going to build an app that takes the name of a makeup product and recommends a makeup recipe to make a similar product using natural ingredients.  The ingredient list, measurements, instructions, safety notes, and source of the recipe will also be provided.


Tech stack list:
- flask
- database: sql
- backend: python
- frontend: html/css
- regex used for recipe matching


Milestone list:
1. create a list of popular mainstream makeup categories
2. Find DIY makeup recipes in each makeup category and collect recipe info (name, category, ingredients, measurements, instructions, description, source, safety notes, reviewer)
3. create SQL database to store categories, recipes, ingredients
4. write recipe recommendation logic
   a. look in name for category name
     - if not found, say "no category found"
     - if found, go to step 2
   b. go through recipes in that category and look for name in recipe name
   c. do a point system and return highest point recipe
5. create homepage and result pages
6. connect frontend to database and recipe recommendation logic (done in init)
7. test
