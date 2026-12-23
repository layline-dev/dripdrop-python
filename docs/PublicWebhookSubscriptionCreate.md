# PublicWebhookSubscriptionCreate

Adds the signing secret, returned exactly once.  Same contract as API keys, which are shown at creation and never again. This is what lets a Zapier app verify signatures: it stores the secret during performSubscribe. There is deliberately no reveal endpoint on the public API — that action is owner-only on the internal API, and adding a key-authenticated way to re-read a live credential would quietly undo it.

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
**secret** | **str** |  | [readonly] 

## Example

```python
from dripdrop.models.public_webhook_subscription_create import PublicWebhookSubscriptionCreate

# TODO update the JSON string below
json = "{}"
# create an instance of PublicWebhookSubscriptionCreate from a JSON string
public_webhook_subscription_create_instance = PublicWebhookSubscriptionCreate.from_json(json)
# print the JSON string representation of the object
print(PublicWebhookSubscriptionCreate.to_json())

# convert the object into a dict
public_webhook_subscription_create_dict = public_webhook_subscription_create_instance.to_dict()
# create an instance of PublicWebhookSubscriptionCreate from a dict
public_webhook_subscription_create_from_dict = PublicWebhookSubscriptionCreate.from_dict(public_webhook_subscription_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


