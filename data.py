import sqlite3
import os  #os used to interact w file system
import re  #re used for regex

DB_FILE = os.path.join(os.path.dirname(__file__), 'data.db')

#=============================[GLOBALS]=============================#
CATEGORIES_COLS = ["category_id", "name", "image_url"]
RECIPES_COLS = ["recipe_id", "category_id", "name", "description", "instructions", "source_url", "safety_notes", "reviewed_by"]
INGREDIENTS_COLS = ["ingredient_id", "name"]
RECIPE_INGREDIENTS_COLS = ["entry_id", "recipe_id", "ingredient_id", "quantity", "unit"]

#=============================[MAKE=TABLES]=============================#

#categories
def create_categories_table():
    command = """
        CREATE TABLE IF NOT EXISTS categories (
            category_id INTEGER PRIMARY KEY,
            name        TEXT    NOT NULL     UNIQUE COLLATE NOCASE,
            image_url   TEXT
        )"""
    sqlite(command)



#recipes
def create_recipes_table():
    command = """
        CREATE TABLE IF NOT EXISTS recipes (
            recipe_id       INTEGER PRIMARY KEY,
            category_id     INTEGER NOT NULL,
            name            TEXT    NOT NULL     COLLATE NOCASE,
            description     TEXT,
            instructions    TEXT    NOT NULL,
            source_url      TEXT,
            safety_notes    TEXT,
            reviewed_by     TEXT
        )"""
    sqlite(command)


#ingredients
def create_ingredients_table():
    command = """
        CREATE TABLE IF NOT EXISTS ingredients (
            ingredient_id   INTEGER PRIMARY KEY,
            name            TEXT    NOT NULL     UNIQUE COLLATE NOCASE
        )"""
    sqlite(command)



#recipe ingredients
def create_recipe_ingredients_table():
    command = """
        CREATE TABLE IF NOT EXISTS recipe_ingredients (
            entry_id        INTEGER PRIMARY KEY,
            recipe_id       INTEGER NOT NULL,
            ingredient_id   INTEGER NOT NULL,
            quantity        REAL    NOT NULL    CHECK(quantity > 0),
            unit            TEXT    NOT NULL
        )"""
    sqlite(command)



def create_tables():
    create_categories_table()
    create_recipes_table()
    create_ingredients_table()
    create_recipe_ingredients_table()


#=============================[CATEGORIES]=============================#

#---------[accessors]---------#

def get_all_categories():
    data = get_col('categories', 'category_id')
    return data


def get_category_name(category_id):
    return get_categories_field(category_id, 'name')


def get_category_image(category_id):
    return get_categories_field(category_id, 'image_url')


def get_category_id(name):
    return get_field('categories', 'name', name, 'category_id')


def get_category_data(category_id):
    keys = CATEGORIES_COLS
    values = get_row('categories', 'category_id', category_id)
    d = list_to_dict(keys, values)
    return d

def get_category_recipes(category_id):
    return get_field_list('recipes', 'category_id', category_id, 'recipe_id')


#---------[modifiers]---------#
def add_category(name, image_url=''):
    name = name.strip()
    add_categories_row([None, name, image_url])
    return 'success'


#---------[categories-helpers]---------#


def get_categories_field(category_id, field_name):
    return get_field('categories', 'category_id', category_id, field_name)


def add_categories_row(values):
    add_row('categories', values)



#=============================[RECIPES]=============================#
#---------[accessors]---------#

def get_all_recipes():
    data = get_col('recipes', 'recipe_id')
    return data


def get_recipe_name(recipe_id):
    return get_recipes_field(recipe_id, 'name')


def get_recipe_category(recipe_id):
    return get_recipes_field(recipe_id, 'category_id')


def get_recipe_description(recipe_id):
    return get_recipes_field(recipe_id, 'description')


def get_recipe_instructions(recipe_id):
    return get_recipes_field(recipe_id, 'instructions')


def get_recipe_source(recipe_id):
    return get_recipes_field(recipe_id, 'source_url')


def get_recipe_safety_notes(recipe_id):
    return get_recipes_field(recipe_id, 'safety_notes')


def get_recipe_reviewer(recipe_id):
    return get_recipes_field(recipe_id, 'reviewed_by')


def get_recipe_data(recipe_id):
    keys = RECIPES_COLS
    values=get_row('recipes', 'recipe_id', recipe_id)
    d = list_to_dict(keys, values)
    return d


def get_recipes_by_category(category_id):
    recipe_ids = get_category_recipes(category_id)
    recipes = []
    for recipe_id in recipe_ids:
        recipes += [get_recipe_data(recipe_id)]
    return recipes



#---------[modifiers]---------#
def add_recipe(category_id, name, instructions, description="", source_url="", safety_notes="", reviewed_by=""):
    add_recipes_row([None, category_id, name, description, instructions, source_url, safety_notes, reviewed_by])
    return "success"


def change_recipe_name(recipe_id, new_name):
    update_recipes_row(recipe_id, 'name', new_name)


def change_recipe_description(recipe_id, new_description):
    update_recipes_row(recipe_id, 'description', new_description)


def change_recipe_instructions(recipe_id, new_instructions):
    update_recipes_row(recipe_id, 'instructions', new_instructions)


def change_recipe_source(recipe_id, new_source):
    update_recipes_row(recipe_id, 'source_url', new_source)


def change_recipe_safety_notes(recipe_id, new_notes):
    update_recipes_row(recipe_id, 'safety_notes', new_notes)


def change_recipe_reviewer(recipe_id, new_reviewer):
    update_recipes_row(recipe_id, 'reviewed_by', new_reviewer)


#---------[verification]---------#


def recipe_exists(recipe_id):
    return recipe_id in get_all_recipes()


def recipe_name_exists(name):
    data = get_row_list('recipes', 'name', name)
    return len(data) > 0


#---------[recipes-helpers]---------#


def get_recipes_field(recipe_id, field_name):
    return get_field('recipes', 'recipe_id', recipe_id, field_name)


def add_recipes_row(values):
    add_row('recipes', values)


def update_recipes_row(recipe_id, col_name, col_val):
    update_row('recipes', 'recipe_id', recipe_id, col_name, col_val)



#=============================[INGREDIENTS]=============================#
#---------[accessors]---------#


#return list of ingredient ids
def get_all_ingredients():
    data = get_col('ingredients', 'ingredient_id')
    return data


def get_ingredient_name(ingredient_id):
    return get_ingredients_field(ingredient_id, 'name')


def get_ingredient_id(name):
    return get_field('ingredients', 'name', name, 'ingredient_id')


def get_ingredient_data(ingredient_id):
    if not ingredient_exists(ingredient_id):
        return {}
    keys = INGREDIENTS_COLS
    values = get_row('ingredients', 'ingredient_id', ingredient_id)
    d = list_to_dict(keys, values)
    return d


#---------[modifiers]---------#

def add_ingredient(name):
    name = name.strip()
    add_ingredients_row([None, name])
    return 'success'

def change_ingredient_name(ingredient_id, new_name):
    update_ingredients_row(ingredient_id, 'name', new_name)


#---------[verification]---------#


def ingredient_exists(ingredient_id):
    return ingredient_id in get_all_ingredients()


def ingredient_name_exists(name):
    data = get_row_list('ingredients', 'name', name)
    return len(data) > 0

#---------[ingredients-helpers]---------#


def get_ingredients_field(ingredient_id, field_name):
    return get_field('ingredients', 'ingredient_id', ingredient_id, field_name)


def add_ingredients_row(values):
    add_row('ingredients', values)


def update_ingredients_row(ingredient_id, col_name, col_val):
    update_row('ingredients', 'ingredient_id', ingredient_id, col_name, col_val)




#=============================[RECIPE=INGREDIENTS]=============================#

#---------[accessors]---------#


#return list of entry ids
def get_all_entries():
    return get_col('recipe_ingredients', 'entry_id')


def get_entry_recipe(entry_id):
    return get_entries_field(entry_id, 'recipe_id')


def get_entry_ingredient(entry_id):
    return get_entries_field(entry_id, 'ingredient_id')


def get_entry_quantity(entry_id):
    return get_entries_field(entry_id, 'quantity')


def get_entry_unit(entry_id):
    return get_entries_field(entry_id, 'unit')


def get_entry_data(entry_id):
    keys = RECIPE_INGREDIENTS_COLS
    values = get_row('recipe_ingredients', 'entry_id', entry_id)
    d = list_to_dict(keys, values)
    return d


#return a list of entry ids for recipe
def get_recipe_entries(recipe_id):
    return get_field_list('recipe_ingredients', 'recipe_id', recipe_id, 'entry_id')


#return ingredient info for recipe
def get_recipe_ingredients(recipe_id):
    entries = get_recipe_entries(recipe_id)
    ingredients = []
    for entry_id in entries:
        d = get_entry_data(entry_id)
        d['name'] = get_ingredient_name(d['ingredient_id'])
        ingredients += [d]
    return ingredients



#---------[modifiers]---------#


def add_recipe_ingredient(recipe_id, ingredient_id, quantity, unit):
    add_entries_row([None, recipe_id, ingredient_id, quantity, unit])
    return 'success'


def change_entry_quantity(entry_id, new_quantity):
    update_entries_row(entry_id, 'quantity', new_quantity)


def change_entry_unit(entry_id, new_unit):
    update_entries_row(entry_id, 'unit', new_unit)


def remove_recipe_ingredient(entry_id):
    delete_row('recipe_ingredients', 'entry_id', entry_id)



#---------[entries-helpers]---------#


def get_entries_field(entry_id, field_name):
    return get_field('recipe_ingredients', 'entry_id', entry_id, field_name)


def add_entries_row(values):
    add_row('recipe_ingredients', values)


def update_entries_row(entry_id, col_name, col_val):
    update_row('recipe_ingredients', 'entry_id', entry_id, col_name, col_val)






#=============================[GENERAL=HELPERS]=============================#

#---------[sqlite]---------#

def sqlite(command, vals=()):
    db = sqlite3.connect(DB_FILE)
    c = db.cursor()
    if vals == ():
        c.execute(command)
    else:
        c.execute(command, vals)
    db.commit()
    db.close()


def sqlite_fetchone(command, vals=()):
    return sqlite_fetchall(command, vals)[0]


def sqlite_fetchall(command, vals=()):
    db = sqlite3.connect(DB_FILE)
    c = db.cursor()
    data = ()
    if vals == ():
        data = c.execute(command).fetchall()
    else:
        data = c.execute(command, vals).fetchall()
    db.commit()
    db.close()
    return data



#---------[access]---------#

# return a list of all items in a column of the table
def get_col(table, col_name):
    # no unsafe/user-provided vars here, safe to use f-strings
    data = sqlite_fetchall(f'SELECT {col_name} FROM {table}')
    return clean_list(data)


# return the first row that has an "id" field matching the given argument
def get_row(table, col_name, ID):
    return get_row_list(table, col_name, ID)[0]


# return all rows that have an "id" field matching the given argument
def get_row_list(table, col_name, ID):
    # use ? for unsafe/user provided variables
    data = sqlite_fetchall(f'SELECT * FROM {table} WHERE {col_name} = ?', (ID,))
    return clean_list_2d(data)


# return all values in a specific field (column) in a row with a matching "id" item
def get_field_list(table, col_name, ID, field):
    # use ? for unsafe/user provided variables
    data = sqlite_fetchall(f'SELECT {field} FROM {table} WHERE {col_name} = ?', (ID,))
    return clean_list(data)


# return one value from the table based on another value in that row (an "id")
def get_field(table, ID_fieldname, ID, field):
    lst = get_field_list(table, ID_fieldname, ID, field)
    if (len(lst) == 0):
        return 'None'
    return lst[0]



#---------[output-convert]---------#


# turn a list of tuples (returned by .fetchall()) into a 1d list
def clean_list(raw_output):
    clean_output = []
    for lst in raw_output:
        for item in lst:
            if str(item) != 'None' and item != "":
                clean_output += [item]
    return clean_output


# turn a list of tuples (returned by .fetchall()) into a 2d list
def clean_list_2d(raw_output):
    clean_output = []
    for lst in raw_output:
        clean_1d = []
        for item in lst:
            if str(item) != 'None':
                clean_1d += [item]
            else:
                clean_1d += ['']
        if len(clean_1d) > 0:
            clean_output += [clean_1d]
    return clean_output


# convert a list of data into a dictionary
def list_to_dict(keys, values):
    if len(keys) != len(values):
        return {}
    dict = {}
    for i in range(len(keys)):
        dict[keys[i]] = values[i]
    return dict


# convert a 2d list of data to a list of dictionaries
def list_2d_to_dict_list(keys, values):
    lst = []
    for val_sublst in values:
        lst += [list_to_dict(keys, val_sublst)]
    return lst

# remove empty and none from a 1d list
def rm_empty(lst):
    cleanlst = [item for item in lst if str(item) != 'None' and item != '']
    if (str(cleanlst) == 'None'):
        cleanlst = []
    return cleanlst


#---------[modify]---------#


def add_row(table, vals):
    command = f'INSERT INTO {table} VALUES ('
    for i in range(len(vals)):
        command += '?,'
    command = command[:-1]
    command += ')'
    vals_tup= tuple(vals)
    sqlite(command, vals_tup)

def update_row(table, ID_fieldname, id, col_name, item):
    command = f'UPDATE {table} SET {col_name} = ? WHERE {ID_fieldname} = ?'
    vals = [item, id]
    vals_tup = tuple(vals)
    sqlite(command, vals_tup)

def delete_row(table, ID_fieldname, id):
    # use ? for unsafe/user provided variables
    sqlite(f'DELETE FROM {table} WHERE {ID_fieldname} = ?', (id,))



#=============================[SEARCH LOGIC]=============================#
#steps: (tldr: using regex to find keywords)
#1. look in name for category name
    # if not found, say "no category found"
    # if found, go to step 2
#2. go through recipes in that category and look for name in recipe name
#3. do a point system and return highest point recipe

def find_category(name):  #step 1
    name = name.lower()
    category_ids = get_all_categories()

    for category_id in category_ids:
        category_name = get_category_name(category_id).lower()

        if re.search(r'\b' + category_name + r'\b', name):
            return category_id

    return None

def get_keywords(name):  #step 2
    name = name.lower()
    keywords = re.findall(r'\b\w+\b', name)

    for i in range(len(keywords)):
        if keywords[i] == 'powdered':
            keywords[i] = 'powder'

    return keywords

def match_score(name, recipe_name, category_id):  #step 3
    keywords = get_keywords(name)
    recipe_keywords = get_keywords(recipe_name)
    category_keywords = get_keywords(get_category_name(category_id))

    score = 0

    for word in recipe_keywords:
        if word in keywords and word not in category_keywords:
            score += 1

    return score

#putting it all tgt --- returns highest point recipe
def search_recipes(name):
    category_id = find_category(name)

    if category_id is None:
        return None

    recipes = get_recipes_by_category(category_id)

    temp = None
    highest_score = -1

    for recipe in recipes:
        score = match_score(name, recipe['name'], category_id)

        if score > highest_score:
            highest_score = score
            temp = recipe

    return temp





# ==============================[INPUTTING INFO]=============================#

if __name__ == '__main__':
    create_tables()

    #---------[categories]---------#

    add_category('Foundation')
    add_category('Blush')
    add_category('Lip gloss')
    add_category('Highlighter')
    add_category('Eyeshadow')
    add_category('Concealer')



    #---------[recipes]---------#

    add_recipe(
        get_category_id('Foundation'),
        'Liquid foundation',
        """1. Melt shea butter, argan oil, and emulsifying wax in a double boiler.
2. Add aloe vera gel and witch hazel. Whisk until smooth.
3. Remove from heat.
4. Slowly add zinc oxide and clay until desired coverage is reached.
5. Slowly add mica and cocoa powder until desired color is reached.
6. Allow a sample to cool and test its color and consistency.
7. Transfer into container and let cool.""",
        'liquid foundation made with natural ingredients',
        'Wellness Mama',
        'Test on inside of arm before putting on face. Shelf life not confirmed.',
        'Wellness Mama research team'
    )


    add_recipe(
        get_category_id('Concealer'),
        'Natural concealer',
        """1. Melt shea butter, argan oil, and emulsifying wax in a double boiler.
2. Add aloe vera gel and witch hazel. Whisk until smooth.
3. Remove from heat.
4. Slowly add zinc oxide and clay until desired coverage is reached.
5. Slowly add cocoa powder until desired color is reached.
6. Allow a sample to cool and test its color and coverage.
7. Transfer into container and let cool.""",
        'Concealer made with natural ingredients with customizable color and coverage.',
        'Wellness Mama',
        'Test on inside of arm before putting on face. Shelf life and preservation not confirmed.',
        'Not specified in provided text'
    )


    add_recipe(
        get_category_id('Blush'),
        'Pale pink powdered blush',
        """1. Mix all ingredients until thoroughly combined.
2. Apply.""",
        'Light pink powder blush made with natural ingredients.',
        'Willow and Sage',
        'Patch test before use. Shelf life not confirmed.',
        'Not specified'
    )


    add_recipe(
        get_category_id('Blush'),
        'Mauve powdered blush',
        """1. Mix all ingredients until thoroughly combined.
2. Apply.""",
        'Mauve powder blush made with natural ingredients.',
        'Willow and Sage',
        'Patch test before use. Shelf life not confirmed.',
        'Not specified'
    )


    add_recipe(
        get_category_id('Blush'),
        'Deep mauve powdered blush',
        """1. Mix all ingredients until thoroughly combined.
2. Apply.""",
        'Deep mauve powder blush made with natural ingredients.',
        'Willow and Sage',
        'Patch test before use. Shelf life not confirmed.',
        'Not specified'
    )


    add_recipe(
        get_category_id('Eyeshadow'),
        'Gold powdered eyeshadow',
        """1. Mix all ingredients until thoroughly combined.""",
        'Gold powdered eyeshadow made with natural ingredients.',
        'Willow and Sage',
        'shelf life not confirmed',
        'Not specified'
    )


    add_recipe(
        get_category_id('Eyeshadow'),
        'Golden brown powdered eyeshadow',
        """1. Mix all ingredients until thoroughly combined.""",
        'Golden brown powdered eyeshadow made with natural ingredients.',
        'Not provided',
        'shelf life not confirmed',
        'Not specified'
    )


    add_recipe(
        get_category_id('Eyeshadow'),
        'Cocoa powdered eyeshadow',
        """1. Mix all ingredients until thoroughly combined.""",
        'Cocoa brown powdered eyeshadow made with natural ingredients.',
        'Willow and Sage',
        'shelf life not confirmed',
        'Not specified'
    )


    add_recipe(
        get_category_id('Lip gloss'),
        'Natural lip gloss',
        """1. Prepare pigment mixture or choose a colored mica.
2. Combine castor oil, cera bellina, and glycerin in a beaker.
3. Heat to 70°C until completely melted.
4. Remove from heat and allow to cool to 55°C, stirring occasionally.
5. Add pigment mixture, essential oil, vitamin E, and Geogard 221.
6. Mix.
7. Pour into lip gloss container.""",
        'Natural tinted lip gloss with a shiny finish.',
        'School of Natural Skincare',
        'Use lip-safe pigments and essential oils. Shelf life not confirmed.',
        'Not specified'
    )


    add_recipe(
        get_category_id('Highlighter'),
        'Glowlighter (Cream Highlighter)',
        """1. Melt jojoba oil, shea butter, and beeswax in a double boiler over low heat.
2. Remove from heat and add glycerin and vitamin E oil.
3. Stir well and add rose powder or mangosteen hibiscus powder depending on the tint you want.
4. Add Soma Elixir and mix thoroughly.
5. Gently add mica powder and stir until evenly combined.
6. Pour into containers and let cool.""",
        'Natural cream highlighter with a soft tint and shimmery finish.',
        'The Wild Apothecary',
        'Avoid inhaling mica powder. Shelf life not confirmed.',
        'Not specified'
    )



    #---------[ingredients]---------#

    ingredients = [
        'Argan oil',
        'Shea butter',
        'Emulsifying wax',
        'Aloe vera gel',
        'Witch hazel',
        'Non-nano zinc oxide',
        'Cocoa powder',
        'Mica powder',
        'Cosmetic clay',
        'Arrowroot powder',
        'Beetroot powder',
        'Ginger',
        'Hibiscus powder',
        'Turmeric',
        'Kelp powder',
        'Nutmeg',
        'Castor oil',
        'Cera bellina',
        'Glycerin',
        'Pigment mixture',
        'Lip-safe essential oil',
        'Vitamin E (95% mixed tocopherols)',
        'Geogard 221',
        'Beeswax',
        'Jojoba oil',
        'Vegetable glycerin',
        'Vitamin E oil',
        'Rose powder or mangosteen hibiscus powder',
        'Soma Elixir'
    ]

    for ingredient in ingredients:
        add_ingredient(ingredient)



    #---------[recipe ingredients]---------#

    recipe_ingredients = {
        'Liquid foundation': [
            ('Argan oil', 2, 'tsp'),
            ('Shea butter', 1, 'tsp'),
            ('Emulsifying wax', 0.5, 'tsp'),
            ('Aloe vera gel', 1, 'tbsp'),
            ('Witch hazel', 1, 'tsp'),
            ('Non-nano zinc oxide', 1, 'tsp'),
            ('Cocoa powder', 0.25, 'tsp'),
            ('Mica powder', 0.5, 'tsp')
        ],

        'Natural concealer': [
            ('Argan oil', 2, 'tsp'),
            ('Shea butter', 1, 'tsp'),
            ('Emulsifying wax', 0.5, 'tsp'),
            ('Aloe vera gel', 1, 'tbsp'),
            ('Witch hazel', 1, 'tsp'),
            ('Non-nano zinc oxide', 2, 'tbsp'),
            ('Cocoa powder', 0.25, 'tsp'),
            ('Cosmetic clay', 0.5, 'tsp')
        ],

        'Pale pink powdered blush': [
            ('Arrowroot powder', 2, 'tsp'),
            ('Beetroot powder', 0.25, 'tsp'),
            ('Ginger', 0.25, 'tsp')
        ],

        'Mauve powdered blush': [
            ('Arrowroot powder', 1, 'tsp'),
            ('Beetroot powder', 1, 'tsp')
        ],

        'Deep mauve powdered blush': [
            ('Arrowroot powder', 1, 'tsp'),
            ('Beetroot powder', 0.5, 'tsp'),
            ('Hibiscus powder', 0.5, 'tsp'),
            ('Cocoa powder', 0.25, 'tsp'),
            ('Ginger', 0.25, 'tsp')
        ],

        'Gold powdered eyeshadow': [
            ('Arrowroot powder', 1, 'tsp'),
            ('Turmeric', 0.5, 'tsp'),
            ('Ginger', 0.5, 'tsp'),
            ('Kelp powder', 0.25, 'tsp')
        ],

        'Golden brown powdered eyeshadow': [
            ('Arrowroot powder', 1, 'tsp'),
            ('Nutmeg', 0.75, 'tsp'),
            ('Turmeric', 0.5, 'tsp'),
            ('Ginger', 0.25, 'tsp')
        ],

        'Cocoa powdered eyeshadow': [
            ('Arrowroot powder', 1, 'tsp'),
            ('Nutmeg', 0.75, 'tsp'),
            ('Cocoa powder', 0.25, 'tsp'),
            ('Beetroot powder', 0.25, 'tsp'),
            ('Ginger', 0.25, 'tsp')
        ],

        'Natural lip gloss': [
            ('Castor oil', 86.8, 'g'),
            ('Cera bellina', 5, 'g'),
            ('Glycerin', 5, 'g'),
            ('Pigment mixture', 2, 'g'),
            ('Lip-safe essential oil', 0.5, 'g'),
            ('Vitamin E (95% mixed tocopherols)', 0.1, 'g'),
            ('Geogard 221', 0.6, 'g')
        ],

        'Glowlighter (Cream Highlighter)': [
            ('Beeswax', 28, 'g'),
            ('Jojoba oil', 57, 'g'),
            ('Shea butter', 141, 'g'),
            ('Vegetable glycerin', 2, 'g'),
            ('Vitamin E oil', 2, 'g'),
            ('Rose powder or mangosteen hibiscus powder', 4, 'tsp'),
            ('Soma Elixir', 0.25, 'tsp'),
            ('Mica powder', 1, 'tsp')
        ]
    }


    for recipe_name in recipe_ingredients:
        recipe_id = get_field('recipes', 'name', recipe_name, 'recipe_id')

        for ingredient, quantity, unit in recipe_ingredients[recipe_name]:
            ingredient_id = get_ingredient_id(ingredient)
            add_recipe_ingredient(recipe_id, ingredient_id, quantity, unit)
