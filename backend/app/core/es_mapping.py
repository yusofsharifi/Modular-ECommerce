product_index_mapping = {
    "mappings": {
        "properties": {
            "title":       {"type": "text", "analyzer": "standard"},
            "description": {"type": "text", "analyzer": "standard"},
            "brand":       {"type": "keyword"},
            "price":       {"type": "float"},
            "attributes":  {"type": "object", "enabled": True},
            "category":    {"type": "keyword"},
        }
    }
}