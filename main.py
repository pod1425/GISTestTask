import os

from dotenv import load_dotenv
from google_sheets import get_data
from data_model import GeographicDataTable
from arcgis_api import push_features_to_layer, get_layer_item


def main():
    load_dotenv()
    sheet_id = os.getenv("SHEET_ID")

    data = get_data(sheet_id, "Дані", "A1", "O30")
    table = GeographicDataTable(data.get("values", []))
    table.process_data(3, 12)
    table.add_data_mapping("arcgis",
                           ["date_1", "Область", "city"]
                           + [f"value_{i}" for i in range(1, 11)]  # i_value_1, i_value_2, ..., i_value_10
                           + ["long", "lat"]
                           )
    mapped_data = table.get_mapped_data("arcgis")
    item_layer = get_layer_item("https://www.arcgis.com",
                                os.getenv("ARCGIS_USERNAME"),
                                os.getenv("ARCGIS_PASSWORD"),
                                os.getenv("ARCGIS_LAYER_ID")
                                )
    push_features_to_layer(item_layer, mapped_data)


if __name__ == "__main__":
    main()
