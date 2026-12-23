"""Offline checks of the requests built for contact, enrollment, opt-out and webhook operations."""

from uuid import UUID

import dripdrop


UUID_SAMPLE = UUID("00000000-0000-4000-8000-000000000001")


def _request(api, operation, **body):
    return getattr(api, f"_{operation}_serialize")(
        **body, _request_auth=None, _content_type=None, _headers=None, _host_index=0
    )


def test_contact_and_enrollment_requests_use_public_routes():
    with dripdrop.ApiClient(dripdrop.Configuration()) as client:
        contacts = dripdrop.ContactsApi(client)
        flows = dripdrop.FlowsApi(client)
        enrollments = dripdrop.EnrollmentsApi(client)
        contact = dripdrop.PublicContact.model_construct(
            first_name="Example",
            primary_email=dripdrop.EmailAddress.model_construct(email="example@example.org"),
        )
        method, url, _, body, _ = _request(
            contacts,
            "bulk_create",
            public_contact_bulk_create_request=dripdrop.PublicContactBulkCreateRequest(
                contacts=[contact], on_duplicate="skip"
            ),
        )
        assert (method, url) == ("POST", "https://api.dripdrop.dev/v1/contacts/bulk/")
        assert body["contacts"][0]["primary_email"] == {"email": "example@example.org"}
        assert body["on_duplicate"] == "skip"
        assert "uuid" not in body["contacts"][0]
        method, url, _, body, _ = _request(
            flows,
            "create_contact_and_enroll_create",
            uuid=UUID_SAMPLE,
            create_contact_and_enroll=dripdrop.CreateContactAndEnroll(
                first_name="Example", email="example@example.org", custom_fields={"source": "website"}
            ),
        )
        assert method == "POST"
        assert url.endswith(f"/v1/flows/{UUID_SAMPLE}/create-contact-and-enroll/")
        assert body["custom_fields"] == {"source": "website"}
        method, url, _, _, query = _request(enrollments, "list", contact_uuid=str(UUID_SAMPLE), flow_uuid=None, ordering=None, page=None, page_size=None)
        assert method == "GET"
        assert url == f"https://api.dripdrop.dev/v1/enrollments/?contact_uuid={UUID_SAMPLE}"
        assert query == []


def test_opt_out_and_webhook_subscriptions_use_public_routes():
    with dripdrop.ApiClient(dripdrop.Configuration()) as client:
        contacts = dripdrop.ContactsApi(client)
        webhooks = dripdrop.WebhooksApi(client)
        method, url, _, body, _ = _request(
            contacts,
            "opt_out_create",
            uuid=UUID_SAMPLE,
            contact_opt_out_request=dripdrop.ContactOptOutRequest(channels=["email"]),
        )
        assert method == "POST"
        assert url.endswith(f"/v1/contacts/{UUID_SAMPLE}/opt-out/")
        assert body == {"channels": ["email"]}
        method, url, _, body, _ = _request(
            webhooks,
            "subscriptions_create",
            public_webhook_subscription_create=dripdrop.PublicWebhookSubscriptionCreate.model_construct(
                target_url="https://example.org/hook", event_types=["contact.unsubscribed"]
            ),
        )
        assert (method, url) == ("POST", "https://api.dripdrop.dev/v1/webhook-subscriptions/")
        assert body == {"target_url": "https://example.org/hook", "event_types": ["contact.unsubscribed"]}
        assert _request(webhooks, "subscriptions_event_types_list")[1].endswith(
            "/v1/webhook-subscriptions/event-types/"
        )
        assert _request(webhooks, "subscriptions_destroy", uuid=UUID_SAMPLE)[1].endswith(
            f"/v1/webhook-subscriptions/{UUID_SAMPLE}/"
        )
