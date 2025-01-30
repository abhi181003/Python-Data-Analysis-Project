"""
Presentation Layer module.

This module provides the user interface for interacting with the pipeline record management system.

Author: Abhishek Aggarwal
"""

from Business_Layer.business_layer import PipelineManager
from Model_Layer.PipelineRecord import PipelineRecord, SummaryPipelineRecord, DetailedPipelineRecord


def display_records(records):
    """
    Author: Abhishek Aggarwal
    Displays a list of pipeline records.

    Parameters:
    ----------
    records : list
        A list of PipelineRecord objects to display.
    """
    for index, record in enumerate(records):
        print(f"Index: {index}, Record: {record}")


def display_menu():
    """
    Author: Abhishek Aggarwal
    Displays the main menu options to the user.
    """
    print("Author: Abhishek Aggarwal")
    print("1. Reload data")
    print("2. Save data")
    print("3. Display all records")
    print("4. Display a single record")
    print("5. Add a new record")
    print("6. Update a record")
    print("7. Delete a record")
    print("8. Display summarized records")
    print("9. Display detailed records")
    print("10. Search records by multiple columns")
    print("11. Generate chart")
    print("12. Exit")

def display_records(records, display_type='basic'):
    """
    Author: Abhishek Aggarwal
    Display pipeline records in the console.
    Args:
    - records (list): List of PipelineRecord objects to be displayed.
    - display_type (str): The type of display ('basic', 'summary', or 'detailed').

    Author: Abhishek Aggarwal
    """
    for index, record in enumerate(records):
        if display_type == 'summary':
            summary_record = SummaryPipelineRecord(record.company, record.pipeline, record.keypoint,
                                                   record.latitude, record.longitude, record.direction,
                                                   record.trade_type, record.product, record.commitment,
                                                   record.uncommit, record.nameplate, record.available_capacity,
                                                   record.reason_for_variance)
            print(f"Index: {index}, {summary_record}")
        elif display_type == 'detailed':
            detailed_record = DetailedPipelineRecord(record.company, record.pipeline, record.keypoint,
                                                     record.latitude, record.longitude, record.direction,
                                                     record.trade_type, record.product, record.commitment,
                                                     record.uncommit, record.nameplate, record.available_capacity,
                                                     record.reason_for_variance)
            print(f"Index: {index}, {detailed_record}")
        else:  # 'basic' or any other unspecified type
            print(f"Index: {index}, {record}")



def main():
    """
    Author: Abhishek Aggarwal
    The main function of the presentation layer that provides a loop to handle user inputs and interact with the PipelineManager.
    """
    manager = PipelineManager('keystone-throughput-and-capacity.csv')

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            manager.reload_data()
            print("Data reloaded.")
        elif choice == '2':
            new_file_path = input("Enter the new file path: ")
            manager.save_data(new_file_path)
            print("Data saved.")
        elif choice == '3':
            display_records(manager.get_records())
        elif choice == '4':
            index = int(input("Enter the index of the record: "))
            record = manager.get_record(index)
            if record:
                print(record)
            else:
                print("Record not found.")
        elif choice == '5':
            # Removed Date fields
            company = input("Enter Company: ")
            pipeline = input("Enter Pipeline: ")
            key_point = input("Enter Key Point: ")
            latitude = input("Enter Latitude: ")
            longitude = input("Enter Longitude: ")
            direction_of_flow = input("Enter Direction Of Flow: ")
            trade_type = input("Enter Trade Type: ")
            product = input("Enter Product: ")
            throughput = input("Enter Throughput (1000 m3/d): ")
            committed_volumes = input("Enter Committed Volumes (1000 m3/d): ")
            uncommitted_volumes = input("Enter Uncommitted Volumes (1000 m3/d): ")
            nameplate_capacity = input("Enter Nameplate Capacity (1000 m3/d): ")
            available_capacity = input("Enter Available Capacity (1000 m3/d): ")
            reason_for_variance = input("Enter Reason For Variance: ")

            new_record = PipelineRecord(
                company=company,
                pipeline=pipeline,
                keypoint=key_point,
                latitude=latitude,
                longitude=longitude,
                direction=direction_of_flow,
                trade_type=trade_type,
                product=product,
                commitment=throughput,
                uncommit=uncommitted_volumes,
                nameplate=nameplate_capacity,
                available_capacity=available_capacity,
                reason_for_variance=reason_for_variance
            )
            manager.add_record(new_record)
            print("Record added.")
        elif choice == '6':
            index = int(input("Enter the index of the record to update: "))
            record = manager.get_record(index)
            if record:
                # Update fields excluding date
                record.company = input(f"Enter new Company (current: {record.company}): ") or record.company
                record.pipeline = input(f"Enter new Pipeline (current: {record.pipeline}): ") or record.pipeline
                record.keypoint = input(f"Enter new Key Point (current: {record.keypoint}): ") or record.keypoint
                record.latitude = input(f"Enter new Latitude (current: {record.latitude}): ") or record.latitude
                record.longitude = input(f"Enter new Longitude (current: {record.longitude}): ") or record.longitude
                record.direction = input(f"Enter new Direction (current: {record.direction}): ") or record.direction
                record.trade_type = input(f"Enter new Trade Type (current: {record.trade_type}): ") or record.trade_type
                record.product = input(f"Enter new Product (current: {record.product}): ") or record.product
                record.commitment = input(f"Enter new Commitment (current: {record.commitment}): ") or record.commitment
                record.uncommit = input(f"Enter new Uncommit (current: {record.uncommit}): ") or record.uncommit
                record.nameplate = input(f"Enter new Nameplate (current: {record.nameplate}): ") or record.nameplate
                record.available_capacity = input(
                    f"Enter new Available Capacity (current: {record.available_capacity}): ") or record.available_capacity
                record.reason_for_variance = input(
                    f"Enter new Reason For Variance (current: {record.reason_for_variance}): ") or record.reason_for_variance

                print("Record updated.")
            else:
                print("Record not found.")
        elif choice == '7':
            index = int(input("Enter the index of the record to delete: "))
            manager.delete_record(index)
            print("Record deleted.")
        elif choice == '8':
            display_records(manager.get_records(), display_type='summary')
        elif choice == '9':
            display_records(manager.get_records(), display_type='detailed')
        elif choice == "10":
            print("Please enter your search criteria. Leave a field blank to skip that column.")

            # Display all searchable fields
            search_criteria = {}
            search_criteria['company'] = input("Company: ").strip()
            search_criteria['pipeline'] = input("Pipeline: ").strip()
            search_criteria['keypoint'] = input("Key Point: ").strip()
            search_criteria['latitude'] = input("Latitude: ").strip()
            search_criteria['longitude'] = input("Longitude: ").strip()
            search_criteria['direction'] = input("Direction Of Flow: ").strip()
            search_criteria['trade_type'] = input("Trade Type: ").strip()
            search_criteria['product'] = input("Product: ").strip()
            search_criteria['commitment'] = input("Throughput (1000 m3/d): ").strip()
            search_criteria['uncommit'] = input("Uncommitted Volumes (1000 m3/d): ").strip()
            search_criteria['nameplate'] = input("Nameplate Capacity (1000 m3/d): ").strip()
            search_criteria['available_capacity'] = input("Available Capacity (1000 m3/d): ").strip()
            search_criteria['reason_for_variance'] = input("Reason For Variance: ").strip()

            # Filter out blank inputs
            search_criteria = {key: value for key, value in search_criteria.items() if value}

            if search_criteria:
                # Perform the search
                results = manager.search_records(list(search_criteria.keys()), list(search_criteria.values()))
                if results:
                    display_records(results)
                else:
                    print("No matching records found.")
            else:
                print("No search criteria entered. Please try again.")

        elif choice == '11':
            attribute = input("Enter the attribute for visualization: ").lower()
            manager.generate_chart(attribute=attribute)

        elif choice == '12':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
