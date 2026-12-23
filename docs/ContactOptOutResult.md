# ContactOptOutResult

Per-channel outcome of a manual opt-out; null means the channel was not requested.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | [**WhatsappEnum**](WhatsappEnum.md) |  | 
**sms** | [**WhatsappEnum**](WhatsappEnum.md) |  | 
**whatsapp** | [**WhatsappEnum**](WhatsappEnum.md) |  | 

## Example

```python
from dripdrop.models.contact_opt_out_result import ContactOptOutResult

# TODO update the JSON string below
json = "{}"
# create an instance of ContactOptOutResult from a JSON string
contact_opt_out_result_instance = ContactOptOutResult.from_json(json)
# print the JSON string representation of the object
print(ContactOptOutResult.to_json())

# convert the object into a dict
contact_opt_out_result_dict = contact_opt_out_result_instance.to_dict()
# create an instance of ContactOptOutResult from a dict
contact_opt_out_result_from_dict = ContactOptOutResult.from_dict(contact_opt_out_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


