# ATI test 9
#
# Phase 3 methodology, two rules by type of organisation:
#
# - NGOs (organisation types 21 to 24) are assessed on a total budget for the
#   previous year, not on forward budgets. The three forward scenarios are guarded
#   against them, and 1.7.4 applies to them only.
# - Five UN Specialized Agencies have governing bodies that approve budgets for two
#   years, so the third forward year is not assessed for them: WHO (XM-DAC-928),
#   FAO (XM-DAC-41301), ILO (XM-DAC-41302), UNESCO (XM-DAC-41304) and UNIDO
#   (XM-DAC-41123). They share type 40 with every other multilateral, so they are
#   named by identifier. The same list is to be applied to 1.8 Country budgets in
#   IATI-Stats (https://github.com/IATI/IATI-Stats/issues/207); keep the two in step.
@iati-organisation
Feature: Organisation budget

  @1.7.1_one_year_forward
  Scenario: Organisation budget is available one year forward
    Given file is an organisation file
     And `reporting-org/@type` is not any of 21, 22, 23 or 24
     Then `total-budget` should be available 1 year forward

  @1.7.2_two_years_forward
  Scenario: Organisation budget is available two years forward
    Given file is an organisation file
     And `reporting-org/@type` is not any of 21, 22, 23 or 24
     Then `total-budget` should be available 2 years forward

  @1.7.3_three_years_forward
  Scenario: Organisation budget is available three years forward
    Given file is an organisation file
     And `reporting-org/@type` is not any of 21, 22, 23 or 24
     And `reporting-org/@ref` is not any of XM-DAC-928, XM-DAC-41301, XM-DAC-41302, XM-DAC-41304 or XM-DAC-41123
     Then `total-budget` should be available 3 years forward

  @1.7.4_previous_year
  Scenario: Organisation budget is available for the previous year
    Given file is an organisation file
     And `reporting-org/@type` is present
     And `reporting-org/@type` is one of 21, 22, 23 or 24
     Then `total-budget` should be available for the previous year
