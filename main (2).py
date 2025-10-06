from pyscript import display, document
from pyscript import display, document

def get_order():
    total_price = 0
    items = []

    if document.getElementById("check1").checked:
        total_price += 150 #price of Nilagang Bulalo
        items.append("Nilagang Bulalo")
    if document.getElementById("check2").checked:
        total_price += 120 #price of Chicken Adobo
        items.append("Chicken Adobo")
    if document.getElementById("check3").checked:
        total_price += 180 #price of Pork Sisig
        items.append("Pork Sisig")
    if document.getElementById("check4").checked:
        total_price += 130 #price of Lumpiang Shanghai
        items.append("Lumpiang Shanghai")
    if document.getElementById("check5").checked:
        total_price += 50 #price of Iced Tea
        items.append("Iced Tea")

    if not items:
        display(" Please select at least one item before proceeding.", target="output")
        return None, 0  # nothing selected

    return items, total_price


def submit_order(e):  
    name = str(document.getElementById("input1").value)
    address = str(document.getElementById("input2").value)
    phone_number = str(document.getElementById("input3").value)

    total_price = get_order()   #call the right function


    document.getElementById("output").textContent = ""

    if not name or not address or not phone_number: 
        display("Please fill in all fields before submitting.", target="output")
        return  #this is a multiline string

    info = f"Name: {name}\nAddress: {address}\nPhone Number: {phone_number}"
    notes = f"Thank you {name} for ordering at Silong Restaurant. Your order will be delivered to {address}. We will contact you at {phone_number} for any updates regarding your order."
    summary = f"{info}\n\n{notes}\n\nTotal: ₱{total_price}" #str

    display(summary, target="output")
    #document.getElementById("output").innerHTML = summary

