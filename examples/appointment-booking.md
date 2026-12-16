# Synthetic example: appointment booking

## Input
A customer can request an appointment by selecting a date and available slot. The system confirms successful bookings and prevents two customers from booking the same slot. Cancellation rules are not yet agreed.

## Example user story
US-001 (FR-001, FR-002): As a customer, I want to select an available appointment slot so that I can reserve an appointment.

- Given an available slot, when a customer successfully submits a booking, then the system confirms the booking.
- Given a slot has already been booked, when another customer attempts to reserve it, then the system prevents the duplicate booking.

## Example traceability
| Requirement | Statement | Source | Test | Status |
|---|---|---|---|---|
| FR-001 | Allow selection and booking of an available slot and confirm success | Input sentence 1–2 | TC-001 | Confirmed in sample |
| FR-002 | Prevent duplicate slot bookings | Input sentence 2 | TC-002 | Confirmed in sample |
| OQ-001 | Define cancellation rules | Input sentence 3 | Not mapped | Open |

## Example tests
| ID | Scenario | Expected result | Execution status |
|---|---|---|---|
| TC-001 | Submit booking for available slot | Booking confirmed | Not run |
| TC-002 | Attempt booking of reserved slot | Duplicate booking prevented | Not run |

No payment, notifications channel, administrator role or cancellation implementation is assumed.
