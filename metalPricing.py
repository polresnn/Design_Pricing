import os
from dotenv import load_dotenv
import requests
load_dotenv()

API_KEY = os.getenv('API_KEY')
BASE_URL = "https://api.metalpriceapi.com/v1/latest"
params = {'api_key':API_KEY,'base':'USD','currencies':'XAU,XAG'}

try:
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        rates = data.get('rates',{})
        gold_price_per_oz = 1 / rates.get('XAU', 0)
        silver_price_per_oz = 1 / rates.get('XAG', 0)
    else:
        print(f"Error: API request failed with status code {response.status_code}")
        print(response.text)

except requests.exceptions.RequestException as e:
    print(f"Network error occurred: {e}")

class Inventory:
    def __init__(self,metalList,piecesCrafted):
        self.metalList = metalList
        self.piecesCrafted = piecesCrafted

    def show(self):
        print("INVENTORY TOTAL")
        if not self.metalList:
            print("empty")
        for metal, quant in self.metalList.items():
            print(f"{metal}: {quant} gr")

    def showPieces(self):
        print("TOTAL PIECES")
        if not self.piecesCrafted:
            print("empty")
        for piece, quant in self.piecesCrafted.items():
            print(f"{piece}: {quant}")

    def addmetal(self):
        add = input("Enter metal you want to add: ")
        addquant = float(input("Enter quantity of it in Oz: "))
        self.metalList.update({add:addquant})

    def addQuantity(self):
        metalName = input("what metal you want to add amount: ")
        if metalName in self.metalList:
            amount = float(input("Enter the amount you want to add: "))
            self.metalList[metalName] += amount
        else:
            print("dont extist")
# create a class or function that already transforms all the metals together to create the desired composition
# subtract the metal from inventory

class Design:
    def __init__(self,DesignName,color,purity,weight):
        self.DesignName = DesignName
        self.color = color
        self.purity = purity
        self.weight = weight

class Karat:
    def __init__(self,color,purity,gold,silver,copper,zinc,palladium):
        self.purity = purity
        self.color = color
        self.gold = gold
        self.silver = silver
        self.copper = copper
        self.zinc = zinc
        self.palladium = palladium

serp = Design("serpenti","yellow","18k",100)
love = Design("love","white","14k",50)
trinity = Design("trinity","rose","10k",120)

karatList = [
    Karat("yellow","9k",0.375,0.425,0.20,0,0),
    Karat("yellow","10k",0.417,0.52,0.063,0,0),
    Karat("yellow","14k",0.583,0.30,0.117,0,0),
    Karat("yellow","18k",0.75,0.15,0.10,0,0),
    Karat("yellow","22k",0.917,0.05,0.02,0.013,0),

    Karat("white","9k",0.375,0.625,0,0,0),
    Karat("white","10k",0.417,0.474,0,0.009,0.10),
    Karat("white","14k",0.583,0.322,0,0,0.095),
    Karat("white","18k",0.75,0,0,0,0.25),

    Karat("rose","9k",0.375,0.20,0.425,0,0),
    Karat("rose","10k",0.417,0.20,0.383,0,0),
    Karat("rose","14k",0.583,0.092,0.325,0,0),
    Karat("rose","18k",0.75,0.092,0.222,0,0),
    Karat("rose","22k",0.917,0,0.084,0,0)
]
def creating(metalList,designList,piecesCrafted):
    showDesigns(designList)
    decision = input("enter name of design: ")
    for design in designList:
        if design.DesignName == decision:
            amount = int(input("how many do you want to create: "))
            metalNeeded = amount * design.metalused
            if design.metal not in metalList:
                print("Metal not found")
            elif metalList[design.metal] >= design.metalused:
                metalList[design.metal] -= metalNeeded
                piecesCrafted.update({design.DesignName:amount})
            else:
                print("not enough metal")
            return
    print("doesnt exist")

def create(metalList,piecesCrafted,name,gold,silver,copper,zinc,palladium):
    amount = int(input("How many do you want to create of this piece: "))
    goldNeeded = amount * gold
    silverNeeded = amount * silver
    copperNeeded = amount * copper
    zincNeeded = amount * zinc
    palladiumNeeded = amount * palladium
    if "gold" not in metalList or "silver" not in metalList or "copper" not in metalList or "zinc" not in metalList or "palladium" not in metalList:
        print("Not all the materials are in inventory")
    elif metalList["gold"] >= goldNeeded and metalList["silver"] >= silverNeeded and metalList["copper"] >= copperNeeded and metalList["zinc"] >= zincNeeded and metalList["palladium"] >= palladiumNeeded:
        metalList["gold"] -= goldNeeded 
        metalList["silver"] -= silverNeeded
        metalList["copper"] -= copperNeeded
        metalList["zinc"] -= zincNeeded
        metalList["palladium"] -= palladiumNeeded
        piecesCrafted.update({name:amount})
    else:
        print("Not enough metal") 

def percent(metalList,designList,piecesCrafted):
    metal_lookup = { (metal.color, metal.purity): metal for metal in karatList }
    showDesigns(designList)
    name = input("Enter design name: ")
    found = False
    for design in designList:
        key = (design.color, design.purity)
        if design.DesignName.lower() == name.lower():
            found = True
            if key in metal_lookup:
                metal = metal_lookup[key]

                gold = design.weight * metal.gold
                silver = design.weight * metal.silver
                copper = design.weight * metal.copper
                zinc = design.weight * metal.zinc
                palladium = design.weight * metal.palladium

                print(f"name design: {design.DesignName}")
                print(f"gold: {gold} grams")
                print(f"silver: {silver} grams")
                print(f"copper: {copper} grams")
                print(f"zinc: {zinc} grams")
                print(f"palladium: {palladium} grams")
                create(metalList,piecesCrafted,name,gold,silver,copper,zinc,palladium)
            else:
                print("Metal combination does not exist")
    if not found:
        print("Design not found")
    
    




def invMenu(metalList,piecesCrafted):
    print("INVENTORY MENU")
    options = ["show materials available","Add a metal","Add to a metal","Show pieces created","exit"]
    inv = Inventory(metalList,piecesCrafted)
    while True:
        for i in range(len(options)):
            print(f"{i+1}.- {options[i]}")
        decision = int(input("Enter the number of option you want: "))
        os.system('clear')
        if decision == 1:
            inv.show()
        elif decision == 2:
            inv.addmetal()
        elif decision == 3:
            inv.addQuantity()
        elif decision == 4:
            inv.showPieces()
        else:
            break
        
def showDesigns(designList):
    print("Designs stored information to create: ")
    for i in range(len(designList)):
        print(f"{i+1}.- Name: {designList[i].DesignName}, color: {designList[i].color}, purity: {designList[i].purity}, weight: {designList[i].weight}")



def main():
    metalList = {"gold":100.0,"silver":100.0,"copper":100.0,"zinc":100.0,"palladium":100.0}
    designList = [serp,love,trinity]
    piecesCrafted = {}
    options = ["Check inventory","Check designs","Create pieces","Exit"]
    while True:
        for i in range(len(options)):
            print(f"{i+1}.- {options[i]}")
        decision = int(input("Enter number option: "))
        os.system('clear')
        if decision == 1:
            invMenu(metalList,piecesCrafted)
        elif decision == 2:
            showDesigns(designList)
        elif decision == 3:
            percent(metalList,designList,piecesCrafted)
        else:
            break

main()