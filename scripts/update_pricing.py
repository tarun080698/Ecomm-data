import csv

# Load prices from Sheet A into a dictionary
def load_prices(sheet_a_path):
    code_to_price = {}
    with open(sheet_a_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            code_to_price[row['code']] = row['price']
    return code_to_price

# Update prices in Sheet B and overwrite it
def update_sheet_b(sheet_b_path, code_to_price):
    updated_rows = []
    with open(sheet_b_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        headers = reader.fieldnames
        for row in reader:
            code = row['code']
            if code in code_to_price:
                row['price'] = code_to_price[code]
            updated_rows.append(row)

    # Write updated rows back to the file
    with open(sheet_b_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(updated_rows)

# Main function
def main():
    sheet_a_path = 'SheetA.csv'
    sheet_b_path = 'SheetB.csv'

    code_to_price = load_prices(sheet_a_path)
    update_sheet_b(sheet_b_path, code_to_price)
    print("✅ Prices in Sheet B updated successfully!")

if __name__ == "__main__":
    main()
