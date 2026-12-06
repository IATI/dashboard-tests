# ATI test 13
# Phase 3 methodology: an incoming commitment (11) counts as well as an outgoing
# commitment (2), so that organisations which implement with funding from others
# are not marked down for having no outgoing commitments.
@iati-activity
Feature: Commitments

  @3.1.1_commitments
  Scenario Outline: Commitment is present
    Given an IATI activity
     And the activity is current
     And `activity-status/@code` is one of 2, 3 or 4
     Then `transaction[transaction-type/@code="2" or transaction-type/@code="11"]` should be present and of non-zero value
