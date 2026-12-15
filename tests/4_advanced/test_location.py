from os.path import dirname, join, realpath
from unittest import TestCase

from bdd_tester import BDDTester
from lxml import etree


class TestSubNational(TestCase):
    def setUp(self):
        self.FILEPATH = dirname(realpath(__file__))
        steps_path = join(self.FILEPATH, '..', '..', 'test_definitions',
                          'step_definitions.py')
        feature_path = join(self.FILEPATH, '..', '..', 'test_definitions',
                            '4_advanced', '4.2_location.feature')

        tester = BDDTester(steps_path)
        self.feature = tester.load_feature(feature_path)
        self.test = self.feature.tests[1] # location point test
        self.codelists = {'GeographicVocabulary': ['A1', 'A2', 'A3', 'A4', 'G1', 'G2']}

    def test_basic_failure(self):
        xml = '''
        <iati-activity>
          <activity-status code="2"/>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is False

    def test_exclusion(self):
        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <recipient-region code="998" />
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)


        assert result is None

    def test_transaction_exclusion(self):

        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <transaction ref="1234" humanitarian="1">
            <aid-type code="B01" />   
          </transaction>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is None

    def test_transaction_exclusion_with_2_trasactions(self):

        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <transaction ref="1234" humanitarian="1">
            <aid-type code="A01" />   
          </transaction>
          <transaction ref="1234" humanitarian="1">
            <aid-type code="B01" />   
          </transaction>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is None

    def test_pass_point(self):
        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <location>
            <point />
          </location>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is True

    def test_pass_location_id(self):
        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <location>
            <location-id vocabulary="G1" code="1453782" />
          </location>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is True

    def test_fail_location_id(self):
        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <location>
            <location-id code="1453782" />
          </location>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is False

    def test_pass_location_administrative(self):
        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <location>
            <administrative vocabulary="G1" level="1" code="1453782" />
          </location>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is True

    def test_fail_location_administrative(self):
        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <location>
            <administrative vocabulary="BAD_CODE" level="1" code="1453782" />
          </location>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is False

    def test_pass_no_vocabularies(self):
        # This should pass because there's a point element,
        # despite the fact that vocabulary is missing for
        # administrative and location-id

        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <location>
            <location-id />
            <administrative />
            <point />
          </location>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is True

    def test_pass_wrong_vocabularies(self):
        # This should pass because there's a point element,
        # despite the fact that vocabulary is missing for
        # administrative and location-id

        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          <location>
            <location-id vocabulary="BAD_CODE" />
            <administrative vocabulary="BAD_CODE" />
            <point />
          </location>
        </iati-activity>
        '''

        activity = etree.fromstring(xml)
        result = self.test(activity, codelists=self.codelists)

        assert result is True


class TestActivityScope(TestCase):
    def setUp(self):
        self.FILEPATH = dirname(realpath(__file__))
        steps_path = join(self.FILEPATH, '..', '..', 'test_definitions',
                          'step_definitions.py')
        feature_path = join(self.FILEPATH, '..', '..', 'test_definitions',
                            '4_advanced', '4.2_location.feature')

        tester = BDDTester(steps_path)
        self.feature = tester.load_feature(feature_path)
        self.codelists = {'GeographicVocabulary': ['A1', 'A2', 'A3', 'A4', 'G1', 'G2']}

    def run_both(self, scope_xml):
        xml = '''
        <iati-activity>
          <activity-status code="2"/>
          {}
        </iati-activity>
        '''.format(scope_xml)
        activity = etree.fromstring(xml)
        return [test(activity, codelists=self.codelists) for test in self.feature.tests]

    def test_not_expected_above_sub_national_scope(self):
        for code in ['1', '2', '3', '4']:
            results = self.run_both('<activity-scope code="{}"/>'.format(code))
            assert results == [None, None], code

    def test_expected_at_sub_national_scope(self):
        for code in ['5', '6', '7', '8']:
            results = self.run_both('<activity-scope code="{}"/>'.format(code))
            assert results == [False, False], code

    def test_expected_when_scope_is_missing(self):
        assert self.run_both('') == [False, False]
