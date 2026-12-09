from os.path import dirname, join, realpath
from unittest import TestCase

from bdd_tester import BDDTester
from lxml import etree


def load(feature_file):
    filepath = dirname(realpath(__file__))
    steps_path = join(filepath, '..', '..', 'test_definitions',
                      'step_definitions.py')
    feature_path = join(filepath, '..', '..', 'test_definitions',
                        '1_organisation', feature_file)
    return BDDTester(steps_path).load_feature(feature_path)


def org_file(org_type=None, ref=None, body=''):
    attrs = ''
    if org_type is not None:
        attrs += ' type="{}"'.format(org_type)
    if ref is not None:
        attrs += ' ref="{}"'.format(ref)
    xml = '<iati-organisation><reporting-org{}/>{}</iati-organisation>'
    return etree.fromstring(xml.format(attrs, body))


def budget(start, end):
    xml = ('<total-budget>'
           '<period-start iso-date="{}"/>'
           '<period-end iso-date="{}"/>'
           '<value>1000</value>'
           '</total-budget>')
    return xml.format(start, end)


class TestDocumentsNotAssessedForNGOs(TestCase):
    """1.3 Allocation policy, 1.4 Procurement policy and 1.6 Audit are not assessed
    for NGOs (organisation types 21 to 24)."""

    def setUp(self):
        self.tests = [
            load('1.3_allocation_policy.feature').tests[0],
            load('1.4_procurement_policy.feature').tests[0],
            load('1.6_audit.feature').tests[0],
        ]

    def test_ngo_types_are_not_relevant(self):
        for test in self.tests:
            for org_type in ('21', '22', '23', '24'):
                assert test(org_file(org_type)) is None

    def test_other_types_are_assessed(self):
        for test in self.tests:
            for org_type in ('10', '40', '60', '70'):
                assert test(org_file(org_type)) is False

    def test_missing_type_is_assessed(self):
        for test in self.tests:
            assert test(org_file()) is False

    def test_document_still_passes_for_other_types(self):
        expected = [('B04', self.tests[0]), ('B05', self.tests[1]),
                    ('B06', self.tests[2])]
        for code, test in expected:
            body = ('<document-link><category code="{}"/></document-link>'
                    .format(code))
            assert test(org_file('10', body=body)) is True


class TestOrganisationBudgetByOrganisationType(TestCase):
    """1.7: NGOs are assessed on the previous year instead of forward budgets, and
    five UN Specialized Agencies are not assessed on the third forward year."""

    def setUp(self):
        feature = load('1.7_organisation_budget.feature')
        (self.year1, self.year2, self.year3,
         self.previous_year) = feature.tests
        self.today = '2026-06-01'
        self.three_years = (budget('2026-01-01', '2026-12-31') +
                            budget('2027-01-01', '2027-12-31') +
                            budget('2028-01-01', '2028-12-31'))

    def test_ngo_not_assessed_on_forward_years(self):
        for org_type in ('21', '22', '23', '24'):
            for test in (self.year1, self.year2, self.year3):
                xml = org_file(org_type, body=self.three_years)
                assert test(xml, today=self.today) is None

    def test_ngo_with_previous_year_budget_passes(self):
        xml = org_file('21', body=budget('2025-01-01', '2025-12-31'))
        assert self.previous_year(xml, today=self.today) is True

    def test_ngo_with_only_forward_budgets_fails(self):
        xml = org_file('21', body=self.three_years)
        assert self.previous_year(xml, today=self.today) is False

    def test_ngo_with_older_budget_fails(self):
        xml = org_file('22', body=budget('2023-01-01', '2023-12-31'))
        assert self.previous_year(xml, today=self.today) is False

    def test_ngo_with_no_budget_fails(self):
        assert self.previous_year(org_file('23'), today=self.today) is False

    def test_previous_year_not_relevant_for_other_types(self):
        body = budget('2025-01-01', '2025-12-31')
        for org_type in ('10', '40', '60'):
            xml = org_file(org_type, body=body)
            assert self.previous_year(xml, today=self.today) is None

    def test_previous_year_not_relevant_when_type_missing(self):
        xml = org_file(body=budget('2025-01-01', '2025-12-31'))
        assert self.previous_year(xml, today=self.today) is None

    def test_two_year_agencies_not_assessed_on_year_three(self):
        refs = ('XM-DAC-928', 'XM-DAC-41301', 'XM-DAC-41302', 'XM-DAC-41304',
                'XM-DAC-41123')
        for ref in refs:
            xml = org_file('40', ref, body=self.three_years)
            assert self.year3(xml, today=self.today) is None

    def test_two_year_agencies_still_assessed_on_years_one_and_two(self):
        xml = org_file('40', 'XM-DAC-41302', body=self.three_years)
        assert self.year1(xml, today=self.today) is True
        assert self.year2(xml, today=self.today) is True

        xml = org_file('40', 'XM-DAC-41302')
        assert self.year1(xml, today=self.today) is False
        assert self.year2(xml, today=self.today) is False

    def test_other_multilaterals_assessed_on_year_three(self):
        # UNDP, and two near misses of a listed identifier.
        for ref in ('XM-DAC-41114', 'XM-DAC-9280', 'XM-DAC'):
            assert self.year3(org_file('40', ref), today=self.today) is False
            xml = org_file('40', ref, body=self.three_years)
            assert self.year3(xml, today=self.today) is True
