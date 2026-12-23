# PublicEventType

The catalog, so an integration can discover what it may subscribe to.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**event_type** | **str** |  | 
**description** | **str** |  | 
**included_in_wildcard** | **bool** |  | 

## Example

```python
from dripdrop.models.public_event_type import PublicEventType

# TODO update the JSON string below
json = "{}"
# create an instance of PublicEventType from a JSON string
public_event_type_instance = PublicEventType.from_json(json)
# print the JSON string representation of the object
print(PublicEventType.to_json())

# convert the object into a dict
public_event_type_dict = public_event_type_instance.to_dict()
# create an instance of PublicEventType from a dict
public_event_type_from_dict = PublicEventType.from_dict(public_event_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


