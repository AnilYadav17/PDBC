from dao.productdao import getProducts

def getAllProducts():
    products = getProducts()
    return products