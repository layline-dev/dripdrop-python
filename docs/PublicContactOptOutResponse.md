# PublicContactOptOutResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**ContactOptOutResult**](ContactOptOutResult.md) |  | 
**contact** | [**PublicContact**](PublicContact.md) |  | 

## Example

```python
from dripdrop.models.public_contact_opt_out_response import PublicContactOptOutResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PublicContactOptOutResponse from a JSON string
public_contact_opt_out_response_instance = PublicContactOptOutResponse.from_json(json)
# print the JSON string representation of the object
print(PublicContactOptOutResponse.to_json())

# convert the object into a dict
public_contact_opt_out_response_dict = public_contact_opt_out_response_instance.to_dict()
# create an instance of PublicContactOptOutResponse from a dict
public_contact_opt_out_response_from_dict = PublicContactOptOutResponse.from_dict(public_contact_opt_out_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


