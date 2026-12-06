# Was 38_networked_data_transactions_with_valid_receiver, then 3.3 in financials;
# moved to advanced fields in the Phase 3 methodology.
# The proposal redefines this as the share of a publisher's spend that is traceable,
# with the direction depending on the publisher's organisation type. It is a
# publisher-level figure that IATI Stats already calculates - see the 4.9 entry in
# ../README.md for the endpoints and the caveats for integrating them.
@iati-activity
Feature: Traceability

  @4.9.1_traceability
  Scenario: Traceability
    Given this test involves activity files from other organisations
     Then skip it
