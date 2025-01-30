# test_pipeline_record_formatting.py
# Author: Abhishek Aggarwal
import unittest
from Model_Layer.PipelineRecord import PipelineRecord, SummaryPipelineRecord, DetailedPipelineRecord


class TestPipelineRecordFormatting(unittest.TestCase):
    def setUp(self):
        """
        Set up a common PipelineRecord instance to use for inheritance.
        Author: Abhishek Aggarwal
        """
        self.record = PipelineRecord(
            company="Company A",
            pipeline="Pipeline X",
            keypoint="KeyPoint 1",
            latitude="12.3456",
            longitude="-65.4321",
            direction="North",
            trade_type="Export",
            product="Oil",
            commitment="5000",
            uncommit="2000",
            nameplate="7000",
            available_capacity="6000",
            reason_for_variance="Maintenance"
        )

    def test_summary_pipeline_record_format(self):
        """
        Test the formatting of SummaryPipelineRecord.
        Author: Abhishek Aggarwal
        """
        summary_record = SummaryPipelineRecord(
            self.record.company, self.record.pipeline, self.record.keypoint,
            self.record.latitude, self.record.longitude, self.record.direction,
            self.record.trade_type, self.record.product, self.record.commitment,
            self.record.uncommit, self.record.nameplate, self.record.available_capacity,
            self.record.reason_for_variance
        )
        expected_output = ("Summary Record: Company: Company A, Pipeline: Pipeline X, KeyPoint: KeyPoint 1, "
                           "Direction: North, Trade Type: Export, Available Capacity: 6000")
        self.assertEqual(str(summary_record), expected_output)

    def test_detailed_pipeline_record_format(self):
        """
        Test the formatting of DetailedPipelineRecord.
        Author: Abhishek Aggarwal
        """
        detailed_record = DetailedPipelineRecord(
            self.record.company, self.record.pipeline, self.record.keypoint,
            self.record.latitude, self.record.longitude, self.record.direction,
            self.record.trade_type, self.record.product, self.record.commitment,
            self.record.uncommit, self.record.nameplate, self.record.available_capacity,
            self.record.reason_for_variance
        )
        expected_output = ("Detailed Record: Company: Company A, Pipeline: Pipeline X, KeyPoint: KeyPoint 1, "
                           "Latitude: 12.3456, Longitude: -65.4321, Direction: North, Trade Type: Export, "
                           "Product: Oil, Commitment: 5000, Uncommit: 2000, Nameplate: 7000, "
                           "Available Capacity: 6000, Reason For Variance: Maintenance")
        self.assertEqual(str(detailed_record), expected_output)


if __name__ == "__main__":
    unittest.main()
