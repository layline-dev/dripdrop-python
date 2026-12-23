# PaginatedPublicCustomFieldDefinitionList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | 
**next** | **str** |  | [optional] 
**previous** | **str** |  | [optional] 
**results** | [**List[PublicCustomFieldDefinition]**](PublicCustomFieldDefinition.md) |  | 

## Example

```python
from dripdrop.models.paginated_public_custom_field_definition_list import PaginatedPublicCustomFieldDefinitionList

# TODO update the JSON string below
json = "{}"
# create an instance of PaginatedPublicCustomFieldDefinitionList from a JSON string
paginated_public_custom_field_definition_list_instance = PaginatedPublicCustomFieldDefinitionList.from_json(json)
# print the JSON string representation of the object
print(PaginatedPublicCustomFieldDefinitionList.to_json())

# convert the object into a dict
paginated_public_custom_field_definition_list_dict = paginated_public_custom_field_definition_list_instance.to_dict()
# create an instance of PaginatedPublicCustomFieldDefinitionList from a dict
paginated_public_custom_field_definition_list_from_dict = PaginatedPublicCustomFieldDefinitionList.from_dict(paginated_public_custom_field_definition_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


