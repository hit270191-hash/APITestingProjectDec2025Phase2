from itertools import product

from faker import Faker
import random
from _datetime import datetime
from datamodels.Cart import Cart
from datamodels.CartItem import CartItem
from datamodels.Product import Product

class Payload:
    faker = Faker()
    categories= ["electronics", "fitness", "home", "furniture", "wearables"]

    def product_payload(self):

        title = self.faker.unique.catch_phrase()
        price = float(self.faker.pricetag().replace("$","").replace(",", ""))
        description = self.faker.sentence()
        category= random.choice(self.categories)
        stock = random.randint(1,100)
        return Product(title, price, description, category, stock)


    def cart_payload(self):
        userId=random.randint(1,100)
        date=datetime.now().strftime("%Y-%m-%d")

        products= []
        no_of_products = random.randint(1,5)

        for i in range(no_of_products):
            product= CartItem(
                productid= random.randint(1,10),
                quantity= random.randint(1,5)
            )

            products.append(product)

        return Cart(userId, date, products)