from fastapi import FastAPI
from tech import products
app=FastAPI()

@app.get("/")
def invite():
    return "hello this is demo"
products1=[
    products(id=1,core="data scientist",subcore="ml",combination="python libraries",role="database",adv="data visualization"),
    products(id=2,core="ml engineer",subcore="machine learning",combination="deep learning",role="data preprocessing",adv="mlops"),
    products(id=3,core="gen ai developer",subcore="machine learning",combination="deep learning",role="RAG",adv="LLMs"),
    products(id=4,core="agentic ai engineer",subcore="machine learning",combination="deep learning",role="gen ai",adv="agent architecture")
    ]

@app.get("/tech")
def get_all_products():
    return products1

@app.get("/tech/{id}")
def retrive_role(id:int):
    for products in products1:
        if products.id==id:
            return products
    return "product not found"

@app.post("/tech")
def add_products(products:products):
    products1.append(products)
    return products
@app.put("/tech")
def update_product(id:int,products:products):
    for i in range(len(products1)):
        if products1[i].id==id:
            products1[i]=products
            return "product was updated successfully"
        
    return "product was not updated"

@app.delete("/tech")
def del_product(id:int):
    for i in range(len(products1)):
        if products1[i].id==id:
            del products1[i]
            return "product is deleted"
        
    return "product is not deleted"