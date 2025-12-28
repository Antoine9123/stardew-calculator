from business.calculators.CropCalculator import CropCalculator
from business.services.CropService import CropService
from business.services.VergerService import VergerService
from gui.GUI import GUI
from model.dao.CropRepository import CropRepository


class CropMenu:

    def __init__(self):
        # Chaque item: {"name": str, "tiles": int}
        self.panier = []

    def display(self) -> None:
        while True:
            GUI.display(
                '''
                        ----------------------------------------------
                        --- CROPS : Cultures ---
                        ----------------------------------------------
                        [1] Calculer par tuiles et noms des croppings
                        
                        [0] Retour
                '''
            )
            choice = GUI.input("Select your wish? ").strip().upper()

            if choice == "1":
                self.displayPanier()

            elif choice == "0":
                return
            else:
                GUI.display("Choix invalide.")

    def displayPanier(self) -> None:
        while True:
            header = (
                "\n----------------------------------------------\n"
                "--- PANIER\n"
                "----------------------------------------------\n"
            )

            content = ""
            if not self.panier:
                content += "(panier vide)\n"
            else:
                for item in self.panier:
                    content += f"- {item['name']} | tiles: {item['tiles']}\n"

            menu = (
                "\n----------------------------------------------\n"
                "[1] Ajouter produit\n"
                "[2] Lancer le calcul\n"
                "[3] Effacer Panier\n"
                
                "[0] Retour\n"
                "----------------------------------------------\n"
            )

            GUI.display(header + content + menu)

            choice = GUI.input("Select your wish? ").strip().upper()

            if choice == "1":
                self.addProduit()
            elif choice == "2":
                self.runCalcul()
            elif choice == "3":
                self.panier.clear()
            elif choice == "0":
                return
            else:
                GUI.display("Choix invalide.")

    def addProduit(self) -> None:
        name = GUI.input("Nom de la denrée: ").strip()
        crops = CropRepository.getByName(name)
        if not crops:
            GUI.display(f"Aucune culture trouvée avec le nom '{name}'.")
            return


        tiles_str = GUI.input("Nombre de tiles: ").strip()
        try:
            tiles = int(tiles_str)
        except ValueError:
            GUI.display("Nombre invalide (entier attendu).")
            return

        if tiles <= 0:
            GUI.display("Nombre de tiles invalide (doit être > 0).")
            return

        for item in self.panier:
            if item["name"].lower() == name.lower():
                item["tiles"] += tiles
                GUI.display("Produit mis à jour dans le panier.")
                return

        self.panier.append({"name": name, "tiles": tiles})
        GUI.display("Produit ajouté au panier.")

    def runCalcul(self) -> None:
        if not self.panier:
            GUI.display("Le panier est vide. Ajoutez des produits avant de lancer le calcul.")
            return
        days = GUI.input("Combien de jours aller vous faire pousser vos plantes ?")
        GUI.display(
            "\n----------------------------------------------\n"
            "--- CALCUL EN COURS ---\n"
            "----------------------------------------------\n"
        )

        total = 0

        for item in self.panier:
            name = item["name"]
            tiles = item["tiles"]

            try:
                result = CropCalculator.getProductivityByTilesAndCrops(name, int(days), tiles)
            except Exception as e:
                GUI.display(f"Erreur pour {name}: {e}")
                continue

            GUI.display(
                f"- {name} | tiles: {tiles} | revenu estimé: {result}"
            )

            total += result

        GUI.display(
            "\n----------------------------------------------\n"
            f"TOTAL ESTIMÉ: {total}\n"
            "----------------------------------------------\n"
        )

        GUI.input("Press Enter to return to the panier menu...")

