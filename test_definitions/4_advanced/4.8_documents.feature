# ATI tests 12, 24, 31, 32, 33, 34 and 35.
#
# Proposal 4.8: "There is currently one indicator which assesses the presence of any
# documents ... the intention here is to disaggregate this into multiple tests, while
# retaining it as a single indicator." All eight tests therefore live in one feature
# file. IATI Stats groups tests by feature filename and scores a component as the
# mean over features, so eight separate files gave documents eight fourteenths of the
# advanced fields component instead of one eighth.
#
# Several scenarios are restricted to larger projects. Phase 3 methodology: conditions
# and evaluation documents are expected over USD 1 million, and impact appraisals over
# USD 100 million. Tender and contract documents keep the earlier provisional figure of
# USD 100,000, which the Phase 3 methodology does not change - see ../README.md.
@iati-activity
Feature: Documents

  # 4.8.1 - ATI test 12
  @4.8.1_budget
  Scenario Outline: Budget document is present
    Given an IATI activity
     And the activity is current
     And `activity-status/@code` is one of 2, 3 or 4
     And `default-aid-type/@code` is not any of A01, A02 or G01
     And `transaction/aid-type/@code` is not any of A01 or A02
     Then `document-link/category[@code="A05"]` should be present

  # 4.8.2 - ATI test 24
  @4.8.2_conditions
  Scenario Outline: Conditions document is present
    Given an IATI activity
     And the activity is current
     And `activity-status/@code` is one of 2, 3 or 4
     And `default-aid-type/@code` is one of A01, A02, C01 or F01
     And the activity value is at least 1000000 USD
     Then `document-link/category[@code="A04"]` should be present

  # 4.8.3 - ATI test 31
  @4.8.3_tender
  Scenario Outline: Tender document is present
    Given an IATI activity
     And the activity is current
     And `activity-status/@code` is one of 2, 3 or 4
     And `default-aid-type/@code` is not any of A01, A02, B02 or G01
     And `transaction/aid-type/@code` is not any of A01, A02 or B02
     And the activity value is at least 100000 USD
     Then `document-link/category[@code="A10"]` should be present

  # 4.8.4 - ATI test 31
  @4.8.4_contract
  Scenario Outline: Contract document is present
    Given an IATI activity
     And the activity is current
     And `activity-status/@code` is one of 2, 3 or 4
     And `default-aid-type/@code` is not any of A01, A02, B02 or G01
     And `transaction/aid-type/@code` is not any of A01, A02 or B02
     And the activity value is at least 100000 USD
     Then `document-link/category[@code="A06"] | document-link/category[@code="A11"]` should be present

  # 4.8.5 - ATI test 32
  @4.8.5_objectives
  Scenario Outline: Objectives document or description is present
    Given an IATI activity
     And the activity is current
     And `activity-status/@code` is one of 2, 3 or 4
     And `default-aid-type/@code` is not G01
     Then `document-link/category[@code="A02"] | description[@type="2"]` should be present

  # 4.8.6 - ATI test 33
  @4.8.6_impact_appraisal
  Scenario Outline: Impact appraisal document is present
    Given an IATI activity
     And the activity is current
     And `activity-status/@code` is one of 2, 3 or 4
     And `default-aid-type/@code` is not any of A01, A02, B01, B02, B03, B04, D01, D02, E01, E02, F01, H01, H02, H03, H04, H05 or G01
     And `transaction/aid-type/@code` is not any of A01, A02, B01, B02, B03, B04, D01, D02, E01, E02, F01, H01, H02, H03, H04, H05 or G01
     And the activity value is at least 100000000 USD
     Then `document-link/category[@code="A01"]` should be present

  # 4.8.7 - ATI test 34. Thresholded because the introduction to proposal 4.8 uses
  # evaluations as its example of something that "may not be realistic or reasonable
  # to expect for smaller projects", even though the table does not mark it [1].
  @4.8.7_performance_and_evaluation
  Scenario Outline: Evaluation document is present
    Given an IATI activity
     And the activity is current
     And `default-aid-type/@code` is not G01
     And either `document-link/category[@code="A07"]` is present, or `activity-status/@code` is one of 3 or 4
     And the activity value is at least 1000000 USD
     Then `document-link/category[@code="A07"]` should be present

  # 4.8.8 - ATI test 35
  @4.8.8_results
  Scenario Outline: Results document is present
    Given an IATI activity
     And the activity is current
     And `activity-status/@code` is one of 2, 3 or 4
     And `default-aid-type/@code` is not any of F01 or G01
     Then `document-link/category[@code="A08"]` should be present
