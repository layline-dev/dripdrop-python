# PaginatedPublicContactList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | 
**next** | **str** |  | [optional] 
**previous** | **str** |  | [optional] 
**results** | [**List[PublicContact]**](PublicContact.md) |  | 

## Example

```python
from dripdrop.models.paginated_public_contact_list import PaginatedPublicContactList

# TODO update the JSON string below
json = "{}"
# create an instance of PaginatedPublicContactList from a JSON string
paginated_public_contact_list_instance = PaginatedPublicContactList.from_json(json)
# print the JSON string representation of the object
print(PaginatedPublicContactList.to_json())

# convert the object into a dict
paginated_public_contact_list_dict = paginated_public_contact_list_instance.to_dict()
# create an instance of PaginatedPublicContactList from a dict
paginated_public_contact_list_from_dict = PaginatedPublicContactList.from_dict(paginated_public_contact_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


