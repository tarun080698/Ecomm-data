# import pandas as pd
# import requests
# import time

# # Load the CSV with company names  # Change this to your actual file
# df = pd.read_csv('scripts/companies.csv')

# # Google Places API Key (replace with your actual key)
# API_KEY = "AIzaSyCW4ZW_JDZbs9YisVPP7UNhAbymSK6uOqk"


# def get_company_address(company_name):
#     """
#     Fetch company address from Google Places API.
#     """
#     base_url = "https://maps.googleapis.com/maps/api/place/findplacefromtext/json"
#     params = {
#         "input": company_name + "headquarters",
#         "inputtype": "textquery",
#         "fields": "name,formatted_address,place_id,business_status,geometry,plus_code,types",
#         "key": API_KEY,
#     }
#     print(company_name)

#     response = requests.get(base_url, params=params)
#     data = response.json()
#     print(data)

#     if "candidates" in data and len(data["candidates"]) > 0:
#         place_id = data["candidates"][0]["place_id"]
#         address = data["candidates"][0]["formatted_address"]
#         return place_id, address
#     return None, None


# def get_headquarters_address(place_id):
#     """
#     Fetch headquarters address using Google Places Details API.
#     """
#     details_url = "https://maps.googleapis.com/maps/api/place/details/json"
#     params = {
#         "place_id": place_id,
#         "fields": "name,formatted_address",
#         "key": API_KEY,
#     }

#     response = requests.get(details_url, params=params)
#     data = response.json()
#     print(place_id, data)

#     if "result" in data:
#         return data["result"].get("formatted_address", None)
#     return None


# # Process all companies
# company_addresses = []
# for index, row in df.iterrows():
#     company_name = row["Vender Procur Name"]

#     place_id, address = get_company_address(company_name)
#     print(place_id, address)

#     if place_id:
#         hq_address = get_headquarters_address(place_id)
#     else:
#         hq_address = None

#     company_addresses.append(
#         {"Company Name": company_name, "Address": address, "HQ Address": hq_address})

#     # To avoid hitting API limits, add a small delay
#     time.sleep(1)

# # Convert to DataFrame and save results
# result_df = pd.DataFrame(company_addresses)
# result_df.to_csv("company_addresses.csv", index=False)

# print("Address fetching completed and saved to company_addresses.csv")


# import pandas as pd
# import json
# import webcolors


# def get_hex_color(color_name):
#     """Convert color name to hex if possible, otherwise return 'not found'."""
#     try:
#         return webcolors.name_to_hex(color_name.lower())
#     except ValueError:
#         return "not found"  # Indicate that the color was not found


# def process_colors(csv_file, column_name, output_json):
#     # Read the CSV file
#     df = pd.read_csv("scripts/product_data.csv")

#     # Extract unique colors from the specified column
#     unique_colors = df[column_name].dropna().unique()

#     # Create JSON structure
#     color_list = [{"Demo Image": "blank.svg"}, {"stripe": "stripe.svg"}]

#     for color in unique_colors:
#         hex_value = get_hex_color(color)
#         color_list.append({color: hex_value})

#     # Save to JSON file
#     output_data = {"colors": color_list}

#     with open(output_json, "a") as json_file:
#         json.dump(output_data, json_file, indent=2)

#     print(f"JSON saved successfully to {output_json}")


# # Example usage
# csv_filename = "colors.csv"  # Replace with your CSV file
# column_name = "Option2 Value"  # Replace with the correct column name
# output_json = "colors.json"

# process_colors(csv_filename, column_name, output_json)

import json


def remove_duplicate_keys(json_file, output_file):
    # Load JSON file
    with open(json_file, "r") as file:
        data = json.load(file)

    # Track seen keys and preserve order
    seen_keys = set()
    unique_colors = []

    for entry in data["colors"]:
        key = list(entry.keys())[0]  # Extract the key (color name)
        if key.lower() not in seen_keys:  # Case-insensitive uniqueness check
            # Store lowercase version to avoid duplicates
            seen_keys.add(key.lower())
            unique_colors.append(entry)  # Add the unique entry

    # Save the updated JSON with unique keys
    output_data = {"colors": unique_colors}

    with open(output_file, "w") as file:
        json.dump(output_data, file, indent=2)

    print(f"Cleaned JSON saved to {output_file}")


# Example usage
input_json = "colors.json"  # Replace with your input JSON file
output_json = "unique_colors.json"
remove_duplicate_keys(input_json, output_json)
