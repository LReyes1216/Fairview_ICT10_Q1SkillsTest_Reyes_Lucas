from pyscript import display, document 
# Used document to support HTML element manipulation

#Variables
business_hours = ("Monday to Friday: 5:00 AM - 9:16 PM", "Saturday to Sunday: 5:00 AM - 8:23 PM")

# This is where I input my displays. These are connected to an ID in the HTML file
display (business_hours[0], target = "hours")
display (business_hours[1], target = "hours")

#This function calculates everything
def calculate_order(e):

    Tax = 0.08

    #These are the raw prices. I used getElementById to get the value of the selected option in the dropdown menu
    price_1 = document.getElementById("price1").value
    price_2 = document.getElementById("price2").value
    price_3 = document.getElementById("price3").value
    price_4 = document.getElementById("price4").value
    price_5 = document.getElementById("price5").value
    price_6 = document.getElementById("price6").value
    price_7 = document.getElementById("price7").value
    price_8 = document.getElementById("price8").value
    price_9 = document.getElementById("price9").value
    price_10 = document.getElementById("price10").value

    #These are the final prices with tax.
    final_price_1 = round(int(price_1) * (1 + Tax))
    final_price_2 = round(int(price_2) * (1 + Tax))
    final_price_3 = round(int(price_3) * (1 + Tax))
    final_price_4 = round(int(price_4) * (1 + Tax))
    final_price_5 = round(int(price_5) * (1 + Tax))
    final_price_6 = round(int(price_6) * (1 + Tax))
    final_price_7 = round(int(price_7) * (1 + Tax))
    final_price_8 = round(int(price_8) * (1 + Tax))
    final_price_9 = round(int(price_9) * (1 + Tax))
    final_price_10 = round(int(price_10) * (1 + Tax))

    total = final_price_1 + final_price_2 + final_price_3 + final_price_4 + final_price_5 + final_price_6 + final_price_7 + final_price_8 + final_price_9 + final_price_10
    #I will convert it to string to make it easier for me to display it
    total_string= str(total)

    name = document.getElementById("fullName").value
    address = document.getElementById("address").value
    contact = document.getElementById("contactNumber").value

    #These are the customer information inputs
    summary = f'''Name: {name}\n
    Address: {address}\n
    Contact Number: {contact}\n
    Total Amount (with tax): ₱{total_string}\n
    Thank you for shopping with us!
    '''
    #This displays the summary in the order summary card
    document.getElementById("order_summary").innerText = summary
    #These are the conditions for the error messages
    if [name, address, contact] == ["", "", ""]:
        display("Please fill out all the fields!", target="order_summary", append=False)
    if total == 0:
            display("No items selected. Please try again!", target="order_summary", append=False)