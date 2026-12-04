# ATI test 6
# Phase 3 methodology: not assessed for NGOs (organisation types 21 to 24). The
# guard makes the result "not relevant" for them, so it is left out of the average.
@iati-organisation
Feature: Procurement policy

  @1.4.1_procurement_policy
  Scenario: Procurement policy is present
    Given file is an organisation file
     And `reporting-org/@type` is not any of 21, 22, 23 or 24
     Then `document-link/category[@code="B05"]` should be present
