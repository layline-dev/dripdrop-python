# PaginatedPublicWebhookSubscriptionList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | 
**next** | **str** |  | [optional] 
**previous** | **str** |  | [optional] 
**results** | [**List[PublicWebhookSubscription]**](PublicWebhookSubscription.md) |  | 

## Example

```python
from dripdrop.models.paginated_public_webhook_subscription_list import PaginatedPublicWebhookSubscriptionList

# TODO update the JSON string below
json = "{}"
# create an instance of PaginatedPublicWebhookSubscriptionList from a JSON string
paginated_public_webhook_subscription_list_instance = PaginatedPublicWebhookSubscriptionList.from_json(json)
# print the JSON string representation of the object
print(PaginatedPublicWebhookSubscriptionList.to_json())

# convert the object into a dict
paginated_public_webhook_subscription_list_dict = paginated_public_webhook_subscription_list_instance.to_dict()
# create an instance of PaginatedPublicWebhookSubscriptionList from a dict
paginated_public_webhook_subscription_list_from_dict = PaginatedPublicWebhookSubscriptionList.from_dict(paginated_public_webhook_subscription_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


