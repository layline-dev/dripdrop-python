# Common workflows

Examples for importing contacts, enrolling them in a flow, keeping opt-outs in sync and subscribing to webhooks. Use an account API key with public API permissions and keep it out of source control. Replace the flow UUID and custom-field keys with your account's values. The API host defaults to `https://api.dripdrop.dev`.

```python
import os
from uuid import UUID
import dripdrop

config = dripdrop.Configuration()
config.api_key["ApiKeyAuth"] = os.environ["DRIPDROP_API_KEY"]
flow_uuid = UUID(os.environ["DRIPDROP_FLOW_UUID"])

with dripdrop.ApiClient(config) as client:
    contacts = dripdrop.ContactsApi(client)
    flows = dripdrop.FlowsApi(client)
    enrollments = dripdrop.EnrollmentsApi(client)
    webhooks = dripdrop.WebhooksApi(client)

    # Create a contact and enroll it in one call. Contact fields and enrollment
    # fields use separate custom-field definitions. A duplicate normally returns
    # 409; only set on_match='create' if duplicate creation is intentional.
    enrolled = flows.create_contact_and_enroll_create(
        flow_uuid,
        dripdrop.CreateContactAndEnroll(
            first_name="Example",
            email="example@example.org",
            custom_fields={"signup_source": "website"},
            enrollment_custom_fields={"batch": "batch-42"},
        ),
    )
    existing = enrollments.list(contact_uuid=str(enrolled.contact.uuid), flow_uuid=str(flow_uuid))
    for item in existing.results:
        print(item.uuid, item.status)

    # Preview duplicates for a bulk import without writing, then import.
    # The generated PublicContact/EmailAddress models currently require
    # response-only fields (uuid, timestamps, email_opted_out) even on requests.
    # model_construct builds the request with only writable fields; it skips
    # validation, so validate your input first.
    contact = dripdrop.PublicContact.model_construct(
        first_name="Example",
        primary_email=dripdrop.EmailAddress.model_construct(email="example2@example.org"),
    )
    preview = contacts.duplicates_create(
        dripdrop.PublicContactDuplicatePreviewRequest(contacts=[contact])
    )
    print(preview.resolutions)
    imported = contacts.bulk_create(
        dripdrop.PublicContactBulkCreateRequest(contacts=[contact], on_duplicate="skip")
    )
    print(imported.created, imported.skipped)

    # Read opt-out status. primary_email.email_opted_out,
    # primary_phone.sms_opted_out and primary_phone.whatsapp_opted_out are
    # readable on each contact; the list endpoint does not filter on them.
    page = contacts.list(page=1, page_size=100)
    for item in page.results:
        if item.primary_email and item.primary_email.email_opted_out:
            print("opted out", item.uuid)

    # Opt a contact out. Suppressions apply to the address, so other contacts
    # sharing it are affected too; this cannot be undone through the API.
    result = contacts.opt_out_create(
        enrolled.contact.uuid,
        dripdrop.ContactOptOutRequest(channels=["email"]),
    )
    print(result.results)

    # List event types available to your account, then subscribe.
    available = {event.event_type for event in webhooks.subscriptions_event_types_list()}
    wanted = {"contact.unsubscribed", "contact.replied"} & available
    # The create model also requires response-only fields; build only the
    # writable ones. Store the returned secret now: it is not returned again.
    subscription = webhooks.subscriptions_create(
        dripdrop.PublicWebhookSubscriptionCreate.model_construct(
            target_url="https://example.org/webhooks/dripdrop",
            event_types=sorted(wanted),
        )
    )
    print(subscription.uuid)
    # Verify each delivery's X-DripDrop-Signature with subscription.secret.
    # webhooks.subscriptions_list() lists subscriptions;
    # webhooks.subscriptions_destroy(subscription.uuid) removes one.
```

## Known limitations

- The contact list supports `search`, `ordering` and pagination, but not opt-out or enrollment filters. Page through contacts and filter client-side.
- There is no bounce event in the webhook catalog; `contact.unsubscribed` and `contact.replied` are available.
- `PublicContact`, nested address models and `PublicWebhookSubscriptionCreate` require response-only fields in their constructors. Use `model_construct` with validated input for write requests until the API publishes separate request schemas.
