# pipeline_record.py
# Author: Abhishek Aggarwal

class PipelineRecord:
    """
    Author: Abhishek Aggarwal
    A class to represent a pipeline fuel record.

    Attributes:
    ----------
    company : str
        The company associated with the record.
    pipeline : str
        The name of the pipeline.
    keypoint : str
        The key point of the pipeline.
    latitude : str
        The latitude of the location.
    longitude : str
        The longitude of the location.
    direction : str
        The direction of flow.
    trade_type : str
        The type of trade involved.
    product : str
        The product being transported.
    commitment : str
        The committed volume.
    uncommit : str
        The uncommitted volume.
    nameplate : str
        The nameplate capacity.
    available_capacity : str
        The available capacity at the time of the record.
    reason_for_variance : str
        The reason for any variance in the expected values.
    """

    def __init__(self, company, pipeline, keypoint, latitude, longitude,
                 direction, trade_type, product, commitment, uncommit,
                 nameplate, available_capacity, reason_for_variance):
        """
        Author: Abhishek Aggarwal
        Initializes PipelineRecord with provided details.
        """
        self.company = company
        self.pipeline = pipeline
        self.keypoint = keypoint
        self.latitude = latitude
        self.longitude = longitude
        self.direction = direction
        self.trade_type = trade_type
        self.product = product
        self.commitment = commitment
        self.uncommit = uncommit
        self.nameplate = nameplate
        self.available_capacity = available_capacity
        self.reason_for_variance = reason_for_variance

    def __str__(self):
        """
        Author: Abhishek Aggarwal
        Returns a string representation of the pipeline fuel record.
        """
        return (f"Company: {self.company}, Pipeline: {self.pipeline}, "
                f"KeyPoint: {self.keypoint}, Latitude: {self.latitude}, "
                f"Longitude: {self.longitude}, Direction: {self.direction}, "
                f"Trade Type: {self.trade_type}, Product: {self.product}, "
                f"Commitment: {self.commitment}, Uncommit: {self.uncommit}, "
                f"Nameplate: {self.nameplate}, Available Capacity: {self.available_capacity}, "
                f"Reason For Variance: {self.reason_for_variance}")

class SummaryPipelineRecord(PipelineRecord):
    """
    Author: Abhishek Aggarwal
    A class to represent a summarized pipeline fuel record.
    """
    def __init__(self, company, pipeline, keypoint, latitude, longitude,
                 direction, trade_type, product, commitment, uncommit,
                 nameplate, available_capacity, reason_for_variance):
        """
        Author: Abhishek Aggarwal
        Initializes SummaryPipelineRecord with provided details.
        """
        super().__init__(company, pipeline, keypoint, latitude, longitude,
                         direction, trade_type, product, commitment, uncommit,
                         nameplate, available_capacity, reason_for_variance)
    def __str__(self):
        """
        Author: Abhishek Aggarwal
        Returns a summarized string representation of the pipeline fuel record.
        """
        return (f"Summary Record: Company: {self.company}, Pipeline: {self.pipeline}, "
                f"KeyPoint: {self.keypoint}, Direction: {self.direction}, "
                f"Trade Type: {self.trade_type}, Available Capacity: {self.available_capacity}")
class DetailedPipelineRecord(PipelineRecord):
    """
    Author: Abhishek Aggarwal
    A class to represent a detailed pipeline fuel record.
    """
    def __init__(self, company, pipeline, keypoint, latitude, longitude,
                 direction, trade_type, product, commitment, uncommit,
                 nameplate, available_capacity, reason_for_variance):
        """
        Author: Abhishek Aggarwal
        Initializes DetailedPipelineRecord with provided details.
        """
        super().__init__(company, pipeline, keypoint, latitude, longitude,
                         direction, trade_type, product, commitment, uncommit,
                         nameplate, available_capacity, reason_for_variance)
    def __str__(self):
        """
        Author: Abhishek Aggarwal
        Returns a detailed string representation of the pipeline fuel record.
        """
        return (f"Detailed Record: Company: {self.company}, Pipeline: {self.pipeline}, "
                f"KeyPoint: {self.keypoint}, Latitude: {self.latitude}, Longitude: {self.longitude}, "
                f"Direction: {self.direction}, Trade Type: {self.trade_type}, Product: {self.product}, "
                f"Commitment: {self.commitment}, Uncommit: {self.uncommit}, Nameplate: {self.nameplate}, "
                f"Available Capacity: {self.available_capacity}, Reason For Variance: {self.reason_for_variance}")
