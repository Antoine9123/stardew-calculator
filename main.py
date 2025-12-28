from database.db_run import init_db
from model.entities.Fruit import Fruit


def print_hi(name):
    init_db()

    apple = Fruit(id=None, name="Poire", price=1.20, alcool_price=2.50, macerate_price=3.10).save()
    print(f"Inserted fruit with id={apple.id}")

if __name__ == '__main__':
    print_hi('PyCharm')

