from gui.GUI import GUI
from gui.menus import VergerMenu, CropMenu
from model.dao.CropRepository import CropRepository
from model.dao.FruitRepository import FruitRepository
from model.entities.Crop import Crop
from model.entities.Fruit import Fruit


class StartMenu:

    @staticmethod
    def displayMenu() -> None:
        while True:
            GUI.display(
                '''
                ----------------------------------------------
                MENU START
                ----------------------------------------------

                [1] VERGER : Alcool & Jare
                [2] CROPS : Champs & Productivity
                
                [A] ADD FRUIT
                [Z] ADD CROP
                
                [Q] QUITTER
                
                '''
            )

            choice = GUI.input("Which would you like to do? ").strip().upper()

            if choice == "1":
                vergerMenu = VergerMenu.VergerMenu()
                vergerMenu.display()

            elif choice == "2":
                cropMenu = CropMenu.CropMenu()
                cropMenu.display()

            elif choice.upper() == "A":
                addFruits()

            elif choice.upper() == "Z":
                addCrops()

            elif choice == "Q":
                GUI.display("Goodbye 👋")
                break

            else:
                GUI.display("Choix invalide. Veuillez réessayer.")

def addFruits():
    GUI.display("---- Add a fruit ----")

    # --- Name (OBLIGATOIRE) ---
    name = GUI.input("Nom du fruit : ").strip()
    if not name:
        GUI.display("Nom invalide.")
        return

    # --- Price ---
    price = None
    price_input = GUI.input("Prix de base : ").strip()
    if price_input:
        try:
            price = float(price_input)
        except ValueError:
            GUI.display("Prix invalide (nombre attendu).")
            return

    # --- Alcool price ---
    alcool_price = None
    alcool_input = GUI.input("Prix alcool : ").strip()
    if alcool_input:
        try:
            alcool_price = float(alcool_input)
        except ValueError:
            GUI.display("Prix alcool invalide.")
            return

    # --- Macerate price ---
    macerate_price = None
    macerate_input = GUI.input("Prix macération : ").strip()
    if macerate_input:
        try:
            macerate_price = float(macerate_input)
        except ValueError:
            GUI.display("Prix macération invalide.")
            return

    # --- Season ---
    season_input = GUI.input("Saison (SPRING / SUMMER / FALL / WINTER) : ").strip().upper()
    season = season_input if season_input else None

    # --- Create entity ---
    fruit = Fruit(
        id=None,
        name=name,
        price=price,
        alcool_price=alcool_price,
        macerate_price=macerate_price,
        season=season,
    )

    # --- Persist ---
    try:
        FruitRepository.insert(fruit)
    except Exception as e:
        GUI.display(f"Erreur lors de l'ajout du fruit : {e}")
        return

    GUI.display(f"Fruit '{fruit.name}' ajouté avec succès (id={fruit.id}).")

def addCrops():
    GUI.display("---- Add a crop ----")

    # --- Name (obligatoire) ---
    name = GUI.input("Nom de la culture : ").strip()
    if not name:
        GUI.display("Nom invalide.")
        return

    # --- Prices (optionnels) ---
    price_input = GUI.input("Prix de base : ").strip()
    price = float(price_input) if price_input else None

    normal_input = GUI.input("Prix normal : ").strip()
    normal_price = float(normal_input) if normal_input else None

    silver_input = GUI.input("Prix silver : ").strip()
    silver_price = float(silver_input) if silver_input else None

    gold_input = GUI.input("Prix gold : ").strip()
    gold_price = float(gold_input) if gold_input else None

    jar_input = GUI.input("Prix en jar : ").strip()
    jare_price = float(jar_input) if jar_input else None

    # --- Growing time (optionnel) ---
    growing_input = GUI.input("Temps de pousse (jours) : ").strip()
    growing_time = int(growing_input) if growing_input else None

    # --- Seasons ---
    isSpring = GUI.input("Pousse au printemps ? (y/n) : ").strip().lower() == "y"
    isSummer = GUI.input("Pousse en été ? (y/n) : ").strip().lower() == "y"
    isAutomn = GUI.input("Pousse en automne ? (y/n) : ").strip().lower() == "y"
    isWinter = GUI.input("Pousse en hiver ? (y/n) : ").strip().lower() == "y"

    # --- Produce more ---
    produce_more = GUI.input("Production multiple ? (y/n) : ").strip().lower() == "y"

    # --- Create entity ---
    crop = Crop(
        id=None,
        name=name,
        price=price,
        normal_price=normal_price,
        silver_price=silver_price,
        gold_price=gold_price,
        jare_price=jare_price,
        growing_time=growing_time,
        isAutomn=isAutomn,
        isWinter=isWinter,
        isSummer=isSummer,
        isSpring=isSpring,
        produce_more=produce_more,
    )

    CropRepository.insert(crop)

    GUI.display(f"Culture '{crop.name}' ajoutée avec succès (id={crop.id}).")





