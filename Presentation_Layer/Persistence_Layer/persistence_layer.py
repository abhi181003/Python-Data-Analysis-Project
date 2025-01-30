import csv
from ..Model_Layer.PipelineRecord import PipelineRecord

def load_csv(file_path):
    """
    Author: Abhishek Aggarwal
    Loads pipeline records from a CSV file.

    Parameters:
    ----------
    file_path : str
        The path to the CSV file.

    Returns:
    -------
    list
        A list of PipelineRecord objects.
    """
    records = []
    try:
     with open(file_path, mode='r') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            record = PipelineRecord(
                company=row['Company'].strip(),
                pipeline=row['Pipeline'].strip(),
                keypoint=row['Key Point'].strip(),
                latitude=row['Latitude'].strip(),
                longitude=row['Longitude'].strip(),
                direction=row['Direction Of Flow'].strip(),
                trade_type=row['Trade Type'].strip(),
                product=row['Product'].strip(),
                commitment=row['Throughput (1000 m3/d)'].strip(),
                uncommit=row['Committed Volumes (1000 m3/d)'].strip(),
                nameplate=row['Nameplate Capacity (1000 m3/d)'].strip(),
                available_capacity=row['Available Capacity (1000 m3/d)'].strip(),
                reason_for_variance=row['Reason For Variance'].strip()
            )
            records.append(record)
    except FileNotFoundError:
        print("The file was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    return records


def save_csv(file_path, records):
    """
    Author: Abhishek Aggarwal
    Saves pipeline records to a CSV file.

    Parameters:
    ----------
    file_path : str
        The path to the CSV file.
    records : list
        A list of PipelineRecord objects to save.
    """
    with open(file_path, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Company', 'Pipeline', 'Key Point', 'Latitude',
                         'Longitude', 'Direction Of Flow', 'Trade Type',
                         'Product', 'Throughput', 'Committed Volumes',
                         'Uncommitted Volumes', 'Nameplate Capacity',
                         'Available Capacity', 'Reason For Variance'])  # Removed 'Date' field
        for record in records:
            writer.writerow([record.company, record.pipeline, record.keypoint,
                             record.latitude, record.longitude, record.direction,
                             record.trade_type, record.product, record.commitment,
                             record.uncommit, record.nameplate,
                             record.available_capacity, record.reason_for_variance])
