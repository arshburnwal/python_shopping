🛒 Python CLI Shopping Program

A menu-driven, dual-role command-line shopping and inventory management system built in Python. The application supports both Seller inventory administration and Buyer shopping cart sessions with automatic stock tracking and itemized billing.

✨ Key Features


🔐 Seller Mode (Password-Protected)

• Authentication Gate: Protects administrative inventory actions behind a seller password (Seller@2010).
• Restock Items: Select any existing product by its Item ID to add new stock units.
• Add New Items: Automatically assigns sequential Item IDs (101, 102, 103, ...) and prevents duplicate item names.
• Delete Existing Items: Remove discontinued products cleanly from all parallel inventory lists.
• Formatted Inventory Table: Displays Item ID, Item Name, Item Price, and available Stock in aligned columns.

🛍️ Buyer Mode

• Live Stock Validation: Prevents ordering zero, negative, or out-of-stock quantities.
• Interactive Cart Session: Add multiple items to a cart by entering their Item IDs.
• Session Cancellation & Rollback: Entering 0 cancels the current session and automatically restores reserved stock back to the store inventory.
• Itemized Checkout Bill: Entering 1 confirms the purchase and prints a detailed breakdown (Item : Quantity x Price = Subtotal) alongside the final total.

🛡️ Input Validation

• Built-in numeric and boundary checks across all menus prevent crashes from invalid text inputs, negative values, or nonexistent IDs.

🛠️ Prerequisites

• Python 3.x (uses only Python's built-in standard features—no external libraries required).

🚀 How to Run

1. Clone the repository:bash
git clone https://github.com/arshburnwal/python_shopping.git
Use code with caution.
2. Navigate into the project directory:bash
cd python_shopping
Use code with caution.
3. Run the program:bash
python arsh_shopping.py
Use code with caution.

💻 Example Usage

text
==========================================
               SHOPPING PROGRAM
==========================================

1. Seller
2. Buyer
3. Exit
Enter Choice (1-3): 2

Welcome Buyer!

Choose Item to purchase:
Item ID     Item Name         Item Price     Stock     
101         Smartphone        15000          10        
102         Toothbrush        20             25        
103         Sunscreen         300            15        

Enter Item ID to buy, '1' to confirm, '0' to cancel the session: 102
Enter Quantity of Toothbrush to buy: 3
3 x Toothbrush added to your cart!

Enter Item ID to buy, '1' to confirm, '0' to cancel the session: 1
Itemised Bill: 
Toothbrush : 3 x 20 = 60
Final Bill: 60
Use code with caution.

📂 Project Structure

text
python_shopping/
├── arsh_shopping.py   # Main CLI shopping and inventory script
└── README.md          # Project documentation
Use code with caution.

👤 Author

• Arsh Burnwal – @arshburnwal