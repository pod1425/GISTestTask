from arcgis.gis import GIS
from arcgis.features import Feature


def get_layer_item(url, username, password, id):
    """
    Authorizes arcgis account and retrieves layer by its id
    :param url: Where to look; typically "https://www.arcgis.com"
    :param username: Name of ArcGIS user authentication is performed under
    :param password: Password of ArcGIS user authentication is performed under
    :param id: ID of the layer
    :return: ready to use layer portal item
    """
    gis = GIS(url, username, password)
    item = gis.content.get(id)
    return item


def push_features_to_layer(layer_item, mapped_data: list[dict], layer_index=0, single_mapping: bool = True):
    """
    Uploads the data to a layer by appending features to a list and sending an "edit_features" request.
    Ignores data points that dont have long and lat keys in them
    :param layer_item: layer item obtained from get_layer_item
    :param mapped_data: data that needs to be uploaded
    :param single_mapping: tells whether all the data in mapped_data uses the same mapping. True by default
    :param layer_index: index of the sub-layer on arcgis item defined in ARCGIS_LAYER_ID
    """
    if not mapped_data:
        return
    if single_mapping:
        keys = mapped_data[0].keys()

    new_features = []
    layer = layer_item.layers[layer_index]
    for record in mapped_data:
        # skip records that doest contain coordinates
        if "long" not in record and "lat" not in record:
            continue
        record_keys = keys if single_mapping else record.keys()
        feature = Feature(
            geometry={
                "x": record["long"],
                "y": record["lat"],
                "spatialReference": {"wkid": 4326}
            },
            attributes={k: record[k] for k in record_keys}
        )
        new_features.append(feature)
    if new_features:
        res = layer.edit_features(adds=new_features)
        # proper logger should be used here, leaving print() for simplicity
        print("Edit layer result: " + res)


def clear_layer(layer_item, layer_index=0):
    """
    Deletes all features from the specified sub-layer of the ArcGIS item.
    :param layer_item: layer item obtained from get_layer_item
    :param layer_index: Index of the sub-layer to clear (default 0)
    """
    layer_to_clear = layer_item.layers[layer_index]
    features = layer_to_clear.query(where="1=1").features
    object_ids = [f.attributes['OBJECTID'] for f in features]

    if object_ids:
        result = layer_to_clear.edit_features(deletes=",".join(map(str, object_ids)))
        # proper logger should be used here, leaving print() for simplicity
        print("Clear layer result:", result)
