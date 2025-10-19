### Example: Search Query DSL

```json
{
  "query": {
    "bool": {
      "must": [
        { "multi_match": { "query": "laptop", "fields": ["title", "description", "brand"] } }
      ],
      "filter": [
        { "term": { "brand": "Dell" } },
        { "range": { "price": { "gte": 1000, "lte": 2000 } } }
      ]
    }
  },
  "size": 10,
  "from": 0
}
```

### Example: Autosuggest DSL

```json
{
  "suggest": {
    "product-suggest": {
      "prefix": "lap",
      "completion": {
        "field": "title",
        "fuzzy": { "fuzziness": 2 }
      }
    }
  }
}
```