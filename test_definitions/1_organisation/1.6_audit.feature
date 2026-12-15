# ATI test 8
# Phase 3 methodology: not assessed for NGOs (organisation types 21 to 24). The
# guard makes the result "not relevant" for them, so it is left out of the average.
@iati-organisation
Feature: Audit report

  @1.6.1_audit
  Scenario: Audit report is present
    Given file is an organisation file
     And `reporting-org/@type` is not any of 21, 22, 23 or 24
     Then `document-link/category[@code="B06"]` should be present
