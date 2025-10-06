from pyscript import display

# Basic Info
restaurant_name = "Silong"
owner_name = "Jabez Libutan"
year_established = 2025

display(restaurant_name, target="restaurantName")
display(f"Owner: {owner_name}", target="ownerName")
display(f"Established: {year_established}", target="yearEstablished")

# Menu Text (single multiline string)
menu_text = """Nilagang Bulalo — ₱150
Chicken Adobo — ₱120
Pork Sisig — ₱180
Lumpiang Shanghai — ₱130
Iced Tea — ₱50"""

# Split menu into lines
menu_lines = menu_text.splitlines()

# Display each menu item automatically
for i, line in enumerate(menu_lines):
    target_id = f"menuItem{i}"
    display(line, target=target_id)

# Tax Rate (float)
tax_rate = 0.125
display(f"Tax Rate: {tax_rate * 100:.1f}%", target="taxRate")

# Business Hours (string)
business_hours = "Business Hours: 9:00 AM - 8:00 PM (Mon-Sat)"
display(business_hours, target="businessHours")
