# ContactOptOutRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channels** | [**List[OptOutChannelEnum]**](OptOutChannelEnum.md) | Channels to opt the contact out of. | 

## Example

```python
from dripdrop.models.contact_opt_out_request import ContactOptOutRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ContactOptOutRequest from a JSON string
contact_opt_out_request_instance = ContactOptOutRequest.from_json(json)
# print the JSON string representation of the object
print(ContactOptOutRequest.to_json())

# convert the object into a dict
contact_opt_out_request_dict = contact_opt_out_request_instance.to_dict()
# create an instance of ContactOptOutRequest from a dict
contact_opt_out_request_from_dict = ContactOptOutRequest.from_dict(contact_opt_out_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


