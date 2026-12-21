# Turnstone Registration API v3.8: integration notes

Tenant: `stonearch`. Issued by Turnstone Registration, Inc., 2 June 2026. Account owner on file: Sandra OBrien, Registrar.

## 1. Create a registration

`POST /v3/tenants/stonearch/registrations`

| Header | Required | Notes |
|---|---|---|
| `Content-Type` | yes | `application/json; charset=utf-8` |
| `Idempotency-Key` | yes | 8 to 64 characters, chosen by the caller. See section 3. |

### Body

| Field | Type | Notes |
|---|---|---|
| `term` | string | `2026-FA` |
| `contact.legal_name` | string | 1 to 100 characters, any Unicode. Stored and printed as sent. |
| `contact.email` | string | Confirmation goes here. |
| `contact.phone` | string | 10 digits or more; punctuation ignored. |
| `students[].legal_name` | string | 1 to 100 characters, any Unicode. Stored and printed as sent. |
| `students[].date_of_birth` | date | `YYYY-MM-DD` |
| `students[].award` | string or null | `A`, `B`, `C` or null. Checked against the award on file. |
| `students[].classes[]` | array | One or two class codes. |
| `quoted_total_cents` | integer | What the page showed the household. See section 2. |
| `payment.method` | string | `card` or `invoice` |
| `payment.card_token` | string | Required for `card`. Leave out for `invoice`. |

Seats are taken when the registration is created, whichever payment method is used. For `invoice`, Turnstone emails the invoice to the contact within a few minutes. Your tenant's due date is 10 days from receipt.

## 2. Price check

Turnstone works out the total from your school's published policy and compares it with `quoted_total_cents`. If they differ by even one cent, the call fails with `409 price_mismatch` and nothing is created.

- Arithmetic is in whole cents, rounded once for each enrollment, half a cent up.
- The early registration discount depends on the time Turnstone receives the call. For 2026-FA the last qualifying second is `2026-08-14T23:59:59-05:00`.

## 3. Repeats

A key identifies one registration for 24 hours.

- Same key, same body: you get the original reply and nothing new is created.
- Same key, different body: `422 idempotency_key_reused`.
- New key: always treated as a new registration, even if the body is identical.

If a call times out, the registration may or may not exist.

## 4. Errors

| Status | Code | Meaning |
|---|---|---|
| 409 | `price_mismatch` | See section 2. The correct total is in `expected_total_cents`. |
| 409 | `class_full` | No seats left. `class` gives the code. |
| 422 | `age_out_of_range` | Age on the first class day is outside `age_min` to `age_max` in the class record. |
| 422 | `card_token_missing` | `card` sent without a token. |
| 422 | `idempotency_key_reused` | See section 3. |
| 503 | `unavailable` | Try again. |

## 5. Catalog export

Runs nightly at 2:15 a.m. Central and replaces `assets/data/classes.js` on your web server. All values are strings. Class records are kept under **Admin > Classes**. The account owner can also press **Export now**.

## 6. Hosted card frame

Loaded from `https://pay.turnstone.example/frame/5`. Current version 5.1.3. The frame posts `{type: "turnstone.token", token}` to the parent page once the card details are complete. The contents of the frame cannot be styled or scripted by the parent page.

## 7. Messages

Confirmation, invoice and waitlist emails are sent by Turnstone. Wording is under **Admin > Messages**, which the account owner can edit.
