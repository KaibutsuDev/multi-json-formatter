import json
import os

# Folder containing your JSON files
json_folder = "not_formatted/"

# Output folder for the formatted files
output_folder = "formatted"
os.makedirs(output_folder, exist_ok=True)

# Iterate through all JSON files
for filename in os.listdir(json_folder):
    if filename.endswith(".json"):
        input_path = os.path.join(json_folder, filename)
        output_path = os.path.join(output_folder, filename)

        # Read and parse the JSON file
        with open(input_path, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError as e:
                print(f"Error in {filename}: {e}")
                continue

        # Write the formatted JSON to the output folder
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

print("✅ Files formatted successfully.")
