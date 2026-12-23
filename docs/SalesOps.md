# Sales Ops integration (SDK 0.1.2)

Install `dripdrop==0.1.2` **after Colin publishes it**. Until then, install this branch for review only. Use an account API key with public API permissions; never put it in source control. Replace the sample flow UUID and custom-field keys with your account's real values. The API host defaults to `https://api.dripdrop.dev`.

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

    # Preferred single-lead route: contact fields and enrollment fields have
    # separate custom-field definitions. A duplicate normally returns 409;
    # do not set on_match='create' unless duplicate creation is intentional.
    enrolled = flows.create_contact_and_enroll_create(
        flow_uuid,
        dripdrop.CreateContactAndEnroll(
            first_name="Example",
            email="example@example.org",
            custom_fields={"sales_source": "verified-lead"},
            enrollment_custom_fields={"sales_batch": "batch-42"},
        ),
    )
    existing = enrollments.list(contact_uuid=str(enrolled.contact.uuid), flow_uuid=str(flow_uuid))
    for item in existing.results:
        print(item.uuid, item.status)

    # A bulk import can preview duplicates without writing. The generated
    # PublicContact/EmailAddress models incorrectly require response-only fields
    # (uuid, timestamps, email_opted_out) even on requests. model_construct
    # safely builds this *request* with only API-writable fields; it does not
    # validate inputs, so validate your leads before constructing it.
    lead = dripdrop.PublicContact.model_construct(
        first_name="Example",
        primary_email=dripdrop.EmailAddress.model_construct(email="example2@example.org"),
    )
    preview = contacts.duplicates_create(
        dripdrop.PublicContactDuplicatePreviewRequest(contacts=[lead])
    )
    print(preview.resolutions)
    imported = contacts.bulk_create(
        dripdrop.PublicContactBulkCreateRequest(contacts=[lead], on_duplicate="skip")
    )
    print(imported.created, imported.skipped)

    # List and page through contacts to reconcile suppression locally. The
    # nested primary_email.email_opted_out, primary_phone.sms_opted_out and
    # primary_phone.whatsapp_opted_out flags are readable; the public API does
    # NOT accept opted-out/not-enrolled filters on its contact list endpoint.
    page = contacts.list(page=1, page_size=100)
    for contact in page.results:
        if contact.primary_email and contact.primary_email.email_opted_out:
            print("suppress", contact.uuid)

    # Explicit, one-way opt-out. Address-scoped suppressions affect other
    # contacts sharing the address; this cannot be revoked through the API.
    result = contacts.opt_out_create(
        enrolled.contact.uuid,
        dripdrop.ContactOptOutRequest(channels=["email"]),
    )
    print(result.results)

    # Discover actual event names in your account before subscribing. The
    # current registry includes contact.unsubscribed and contact.replied;
    # there is NO delivery-bounce event in the outbound webhook catalog.
    available = {event.event_type for event in webhooks.subscriptions_event_types_list()}
    wanted = {"contact.unsubscribed", "contact.replied"} & available
    # The create model likewise has response-only required fields. Build only
    # the writable request fields. Persist the returned secret securely *now*:
    # it will never be returned on a subsequent list/retrieve call.
    subscription = webhooks.subscriptions_create(
        dripdrop.PublicWebhookSubscriptionCreate.model_construct(
            target_url="https://example.org/webhooks/dripdrop",
            event_types=sorted(wanted),
        )
    )
    print(subscription.uuid)
    # Store subscription.secret in a secret manager; verify each delivery's
    # X-DripDrop-Signature using the server's documented signing contract.
    # webhooks.subscriptions_list() lists subscriptions;
    # webhooks.subscriptions_destroy(subscription.uuid) removes one.
```

**Limitations:** The public contact list exposes `search`, `ordering`, and pagination, not suppression or flow-exclusion query filters. Fetch all pages and filter locally to reconcile, or add server-side filters to Drip Drop's *public* API in a separate backend PR. Reply events are supported as `contact.replied`; provider `email.bounced` ingestion is not an outbound webhook event. `PublicContact`, nested address, and webhook-create models currently require server-generated response-only fields in their constructors; the `model_construct` workaround must only be used for carefully validated write payloads. The SDK cannot fix that cleanly without upstream request/response schema separation.
