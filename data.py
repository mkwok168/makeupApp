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



