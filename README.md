# Invoice Generator

This Python CLI app helps generate professional-looking invoices in PDF format.

## Features
- Input client info, invoice number, date
- Add multiple line items (description, quantity, price)
- Auto-calculates total and generates a PDF

## How to Run

1. Run the setup script:
    ```
    setup_env.bat
    ```

2. Activate the virtual environment:
    ```
    venv\Scripts\activate
    ```

3. Run the app:
    ```
    python main.py
    ```

4. Your invoice will be saved in the current folder as `Invoice_<invoice_number>.pdf`.

## Example
```
Client Name: Acme Corp
Invoice Number: 101
Date: 2025-06-23

Item Description: Web Design
Quantity: 1
Unit Price: ₹25000
...
```