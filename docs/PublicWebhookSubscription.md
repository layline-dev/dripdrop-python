# PublicWebhookSubscription

A webhook subscription as seen through the public API.  Narrower than the internal endpoint serializer on purpose: an integration needs to subscribe, list what it subscribed to, and unsubscribe. Health counters and disable reasons belong to the dashboard, which is where a human can act on them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**uuid** | **UUID** |  | [readonly] 
**created** | **datetime** |  | [readonly] 
**modified** | **datetime** |  | [readonly] 
**target_url** | **str** |  | 
**description** | **str** |  | [optional] 
**event_types** | **List[str]** |  | 
**api_version** | **str** |  | [readonly] 
**is_active** | **bool** |  | [readonly] 

## Example

```python
from dripdrop.models.public_webhook_subscription import PublicWebhookSubscription

# TODO update the JSON string below
json = "{}"
# create an instance of PublicWebhookSubscription from a JSON string
public_webhook_subscription_instance = PublicWebhookSubscription.from_json(json)
# print the JSON string representation of the object
print(PublicWebhookSubscription.to_json())

# convert the object into a dict
public_webhook_subscription_dict = public_webhook_subscription_instance.to_dict()
# create an instance of PublicWebhookSubscription from a dict
public_webhook_subscription_from_dict = PublicWebhookSubscription.from_dict(public_webhook_subscription_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


