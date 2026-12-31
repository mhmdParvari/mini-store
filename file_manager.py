import json

class JsonManager:
    def save_data(self, data):
        with open('products.json', 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def load_data(self):
        try:
            with open('products.json', 'r', encoding='utf-8') as file:
                return json.load(file)
        except:
            return