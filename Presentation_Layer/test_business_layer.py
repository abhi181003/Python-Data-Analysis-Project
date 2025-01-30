"""
Unit tests for PipelineManager.
Author: Abhishek Aggarwal
"""

import unittest
from Business_Layer.business_layer import PipelineManager
from Model_Layer.PipelineRecord import PipelineRecord

class TestPipelineManager(unittest.TestCase):

    def setUp(self):
        """
        Author: Abhishek Aggarwal
        Set up the test environment by initializing a PipelineManager
        with a small set of test data.
        """
        self.manager = PipelineManager('keystone-throughput-and-capacity.csv')
        self.manager.records = [
            PipelineRecord("Company A", "Pipeline 1", "Key Point 1", "10.0", "20.0", "North", "Import", "Product A", "1000", "800", "200", "1200",  "No variance"),
            PipelineRecord("Company B", "Pipeline 2", "Key Point 2", "15.0", "25.0", "South", "Export", "Product B", "1200", "900", "300", "1500",  "Seasonal maintenance")
        ]

    def test_add_record(self):
        """
        Author: Abhishek Aggarwal
        Test if the program adds a new record into the sequential data structure.
        """
        new_record = PipelineRecord("Company C", "Pipeline 3", "Key Point 3", "12.0", "22.0", "East", "Import", "Product C", "1100", "850", "250", "1300",  "New connection")
        self.manager.add_record(new_record)

        self.assertEqual(len(self.manager.records), 3)
        self.assertEqual(self.manager.get_record(2).company, "Company C")
        self.assertEqual(self.manager.get_record(2).pipeline, "Pipeline 3")
        self.assertEqual(self.manager.get_record(2).keypoint, "Key Point 3")
        self.assertEqual(self.manager.get_record(2).latitude, "12.0")
        self.assertEqual(self.manager.get_record(2).longitude, "22.0")
        self.assertEqual(self.manager.get_record(2).direction, "East")
        self.assertEqual(self.manager.get_record(2).trade_type, "Import")
        self.assertEqual(self.manager.get_record(2).product, "Product C")
        self.assertEqual(self.manager.get_record(2).commitment, "1100")
        self.assertEqual(self.manager.get_record(2).uncommit, "850")
        self.assertEqual(self.manager.get_record(2).nameplate, "250")
        self.assertEqual(self.manager.get_record(2).available_capacity, "1300")
        self.assertEqual(self.manager.get_record(2).reason_for_variance, "New connection")

    def test_update_record(self):
        """
        Author: Abhishek Aggarwal
        Test if the program updates a record in the sequential data structure as expected.
        """
        updated_record = PipelineRecord("Company A", "Pipeline 1", "Key Point 1", "11.0", "21.0", "North", "Import", "Product A", "1050", "800", "250", "1250",  "Updated maintenance")
        self.manager.update_record(0, updated_record)
        record = self.manager.get_record(0)

        self.assertEqual(record.company, "Company A")
        self.assertEqual(record.pipeline, "Pipeline 1")
        self.assertEqual(record.keypoint, "Key Point 1")
        self.assertEqual(record.latitude, "11.0")
        self.assertEqual(record.longitude, "21.0")
        self.assertEqual(record.direction, "North")
        self.assertEqual(record.trade_type, "Import")
        self.assertEqual(record.product, "Product A")
        self.assertEqual(record.commitment, "1050")
        self.assertEqual(record.uncommit, "800")
        self.assertEqual(record.nameplate, "250")
        self.assertEqual(record.available_capacity, "1250")
        self.assertEqual(record.reason_for_variance, "Updated maintenance")

if __name__ == '__main__':
    unittest.main()
