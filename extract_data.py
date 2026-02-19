import json
import ast

def extract_data():
    try:
        with open('main.43c7e55669439ab94160.js', 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print("File not found.")
        return

    start_marker = "ae1H:function(t){t.exports=JSON.parse('"
    start_index = content.find(start_marker)

    if start_index == -1:
        print("Could not find the start marker.")
        return

    json_start = start_index + len(start_marker)

    current_index = json_start
    json_end = -1

    while current_index < len(content):
        quote_index = content.find("'", current_index)

        if quote_index == -1:
            print("Could not find the end quote.")
            return

        backslash_count = 0
        i = quote_index - 1
        while i >= json_start and content[i] == '\\':
            backslash_count += 1
            i -= 1

        if backslash_count % 2 == 0:
            json_end = quote_index
            break
        else:
            current_index = quote_index + 1

    if json_end == -1:
        print("Could not find the end of the JSON string.")
        return

    json_str_literal = content[json_start:json_end]

    try:
        # Use ast.literal_eval to decode the JS string literal
        js_decoded = ast.literal_eval(f"'{json_str_literal}'")
        data = json.loads(js_decoded)

        with open('extracted_data.json', 'w', encoding='utf-8') as outfile:
            json.dump(data, outfile, indent=2, ensure_ascii=False)

        print("Successfully extracted data to extracted_data.json")

    except Exception as e:
        print(f"Error parsing JSON: {e}")
        try:
            fixed_json = json_str_literal.replace("\\'", "'")
            fixed_json = fixed_json.replace('\\\n', '')

            data = json.loads(fixed_json)
            with open('extracted_data.json', 'w', encoding='utf-8') as outfile:
                json.dump(data, outfile, indent=2, ensure_ascii=False)
            print("Successfully extracted data (fallback method)")
        except Exception as e2:
            print(f"Fallback also failed: {e2}")
            with open('debug_raw.txt', 'w', encoding='utf-8') as debugfile:
                debugfile.write(json_str_literal)

if __name__ == "__main__":
    extract_data()
