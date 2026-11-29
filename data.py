import sqlite3
import os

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


