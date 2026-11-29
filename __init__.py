from flask import Flask, render_template, request
import data

app = Flask(__name__)

#creates db when flask starts
data.create_tables()

@app.route("/")
def home():
    return render_template("homepage.html")

@app.route('/search', methods=['POST'])
def search():
    name = request.form['name']
    recipe = data.search_recipes(name)
    if recipe is None:
        return render_template('homepage.html', error='This product is not supported yet')
    ingredients = data.get_recipe_ingredients(recipe['recipe_id'])
    return render_template('results.html', recipe=recipe, ingredients=ingredients)

if __name__ == "__main__":
    app.run(debug=True)