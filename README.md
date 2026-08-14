# Shopping Cart System

A simple command-line shopping cart application built with Python to demonstrate object-oriented programming concepts.

## Features

- **Browse Products**: View all available items with prices and stock levels
- **Add to Cart**: Select products and specify quantities with stock validation
- **View Cart**: Display all items in your shopping cart with individual prices
- **Checkout**: Calculate and display the total bill for your purchase
- **Stock Management**: Automatic stock reduction after each purchase

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Clone or download this repository
2. Navigate to the project directory

## Usage

Run the application:

```bash
python3 smp.py
```  

### Menu Options


1. View Products  - Browse available items and add to cart
2. View Cart      - See items in your shopping cart
3. Checkout       - Complete your purchase and view total bill
4. Exit           - Leave the store


### Example Interaction


Welcome to the shop:
1:View products
2:View cart
3:Checkout
4:Exit
Enter your choice: 1

Name:laptop
Price:$400
Quantity_left:10

Name:phone
Price:$300
Quantity_left:10
...

what product would you like to purchase? :laptop
How many pieces? 2
Added 2 laptop to your cart


## Available Products

All prices in USD:

| Product | Price | Stock |
|---------|-------|-------|
| Laptop  | $400  | 10    |
| Phone   | $300  | 10    |
| Keyboard| $100  | 10    |
| Shirt   | $40   | 10    |
| Shorts  | $30   | 10    |
| Cap     | $10   | 10    |
| Eggs    | $12   | 10    |
| Milk    | $10   | 10    |

## How It Works

- **Category Class**: Manages products and shopping cart using class variables
- **Product Storage**: 8 pre-loaded products with name, price, and quantity
- **Cart Storage**: Items stored as dictionaries with product name, quantity, and price
- **Stock Tracking**: Stock automatically decreases when items are added to cart

## Notes

- This is a learning project demonstrating OOP concepts
- Cart data is stored only during the current session (resets when program exits)
- All product names are case-insensitive
- Quantity must be at least 1 and cannot exceed available stock

## Future Enhancements that could be made to such a project

- Persistent storage (CSV/Database)
- User accounts and order history
- Discount and coupon system
- GUI interface
- Input validation and error handling
