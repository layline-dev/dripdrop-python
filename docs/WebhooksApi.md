# dripdrop.WebhooksApi

All URIs are relative to *https://api.dripdrop.dev*

Method | HTTP request | Description
------------- | ------------- | -------------
[**subscriptions_create**](WebhooksApi.md#subscriptions_create) | **POST** /v1/webhook-subscriptions/ | Create a webhook subscription
[**subscriptions_destroy**](WebhooksApi.md#subscriptions_destroy) | **DELETE** /v1/webhook-subscriptions/{uuid}/ | Delete a webhook subscription
[**subscriptions_event_types_list**](WebhooksApi.md#subscriptions_event_types_list) | **GET** /v1/webhook-subscriptions/event-types/ | List available event types
[**subscriptions_list**](WebhooksApi.md#subscriptions_list) | **GET** /v1/webhook-subscriptions/ | List webhook subscriptions
[**subscriptions_retrieve**](WebhooksApi.md#subscriptions_retrieve) | **GET** /v1/webhook-subscriptions/{uuid}/ | Retrieve a webhook subscription


# **subscriptions_create**
> PublicWebhookSubscriptionCreate subscriptions_create(public_webhook_subscription_create)

Create a webhook subscription

Subscribe a URL to one or more event types. The response contains the signing `secret` — store it now, it is never returned again. Use it to verify the `X-DripDrop-Signature` header on every delivery.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import dripdrop
from dripdrop.models.public_webhook_subscription_create import PublicWebhookSubscriptionCreate
from dripdrop.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.dripdrop.dev
# See configuration.py for a list of all supported configuration parameters.
configuration = dripdrop.Configuration(
    host = "https://api.dripdrop.dev"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with dripdrop.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = dripdrop.WebhooksApi(api_client)
    public_webhook_subscription_create = dripdrop.PublicWebhookSubscriptionCreate() # PublicWebhookSubscriptionCreate | 

    try:
        # Create a webhook subscription
        api_response = api_instance.subscriptions_create(public_webhook_subscription_create)
        print("The response of WebhooksApi->subscriptions_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->subscriptions_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **public_webhook_subscription_create** | [**PublicWebhookSubscriptionCreate**](PublicWebhookSubscriptionCreate.md)|  | 

### Return type

[**PublicWebhookSubscriptionCreate**](PublicWebhookSubscriptionCreate.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **subscriptions_destroy**
> subscriptions_destroy(uuid)

Delete a webhook subscription

Stop delivering events to this URL. Deliveries already queued are dropped.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import dripdrop
from dripdrop.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.dripdrop.dev
# See configuration.py for a list of all supported configuration parameters.
configuration = dripdrop.Configuration(
    host = "https://api.dripdrop.dev"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with dripdrop.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = dripdrop.WebhooksApi(api_client)
    uuid = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 

    try:
        # Delete a webhook subscription
        api_instance.subscriptions_destroy(uuid)
    except Exception as e:
        print("Exception when calling WebhooksApi->subscriptions_destroy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **UUID**|  | 

### Return type

void (empty response body)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | No response body |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **subscriptions_event_types_list**
> List[PublicEventType] subscriptions_event_types_list()

List available event types

The events this account can subscribe to, with descriptions.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import dripdrop
from dripdrop.models.public_event_type import PublicEventType
from dripdrop.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.dripdrop.dev
# See configuration.py for a list of all supported configuration parameters.
configuration = dripdrop.Configuration(
    host = "https://api.dripdrop.dev"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with dripdrop.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = dripdrop.WebhooksApi(api_client)

    try:
        # List available event types
        api_response = api_instance.subscriptions_event_types_list()
        print("The response of WebhooksApi->subscriptions_event_types_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->subscriptions_event_types_list: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[PublicEventType]**](PublicEventType.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **subscriptions_list**
> PaginatedPublicWebhookSubscriptionList subscriptions_list(page=page, page_size=page_size)

List webhook subscriptions

Every webhook subscription on the account, however it was created.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import dripdrop
from dripdrop.models.paginated_public_webhook_subscription_list import PaginatedPublicWebhookSubscriptionList
from dripdrop.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.dripdrop.dev
# See configuration.py for a list of all supported configuration parameters.
configuration = dripdrop.Configuration(
    host = "https://api.dripdrop.dev"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with dripdrop.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = dripdrop.WebhooksApi(api_client)
    page = 56 # int | A page number within the paginated result set. (optional)
    page_size = 56 # int | Number of results to return per page. (optional)

    try:
        # List webhook subscriptions
        api_response = api_instance.subscriptions_list(page=page, page_size=page_size)
        print("The response of WebhooksApi->subscriptions_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->subscriptions_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| A page number within the paginated result set. | [optional] 
 **page_size** | **int**| Number of results to return per page. | [optional] 

### Return type

[**PaginatedPublicWebhookSubscriptionList**](PaginatedPublicWebhookSubscriptionList.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **subscriptions_retrieve**
> PublicWebhookSubscription subscriptions_retrieve(uuid)

Retrieve a webhook subscription

Subscribe to account events.

No update action: an integration that wants different events unsubscribes and
subscribes again, which is also how Zapier's REST Hook lifecycle works. That
keeps the signing secret tied to one immutable subscription rather than
surviving a change of target URL.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import dripdrop
from dripdrop.models.public_webhook_subscription import PublicWebhookSubscription
from dripdrop.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.dripdrop.dev
# See configuration.py for a list of all supported configuration parameters.
configuration = dripdrop.Configuration(
    host = "https://api.dripdrop.dev"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with dripdrop.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = dripdrop.WebhooksApi(api_client)
    uuid = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 

    try:
        # Retrieve a webhook subscription
        api_response = api_instance.subscriptions_retrieve(uuid)
        print("The response of WebhooksApi->subscriptions_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->subscriptions_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **UUID**|  | 

### Return type

[**PublicWebhookSubscription**](PublicWebhookSubscription.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

