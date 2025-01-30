from Presentation_Layer.Persistence_Layer.persistence_layer import load_csv, \
    save_csv
import matplotlib.pyplot as plot

class PipelineManager:
    """
    Author: Abhishek Aggarwal
    A class to manage pipeline records from a CSV file.

    Attributes:
    ----------
    file_path : str
        The path to the CSV file.
    records : list
        A list of PipelineRecord objects.
    """

    def __init__(self, file_path):
        """
        Author: Abhishek Aggarwal
        Initializes PipelineManager with a file path and loads data.

        Parameters:
        ----------
        file_path : str
            The path to the CSV file.
        """
        self.file_path = file_path
        self.records = load_csv(file_path)

    def reload_data(self):
        """
        Author: Abhishek Aggarwal
        Reloads data from the CSV file into the records list.
        """
        self.records = load_csv(self.file_path)

    def save_data(self, new_file_path):
        """
        Author: Abhishek Aggarwal
        Saves the current records to a new CSV file.
        Parameters:
        ----------
        new_file_path : str
            The path to the new CSV file where records will be saved.
        """
        save_csv(new_file_path, self.records)

    def get_records(self):
        """
        Author: Abhishek Aggarwal
        Returns all pipeline records.
        Returns:
        -------
        list
            A list of all PipelineRecord objects.
        """
        return self.records

    def get_record(self, index):
        """
        Author: Abhishek Aggarwal
        Returns a specific pipeline record by index.
        Parameters:
        ----------
        index : int
            The index of the record.

        Returns:
        -------
        PipelineRecord or None
            The PipelineRecord if index is valid, otherwise None.
        """
        if 0 <= index < len(self.records):
            return self.records[index]
        else:
            return None

    def add_record(self, record):
        """
        Author: Abhishek Aggarwal
        Adds a new pipeline record to the list.
        Parameters:
        ----------
        record : PipelineRecord
            The PipelineRecord object to be added.
        """
        self.records.append(record)

    def update_record(self, index, updated_record):
        """
        Author: Abhishek Aggarwal
        Updates an existing pipeline record at a given index.

        Parameters:
        ----------
        index : int
            The index of the record to be updated.
        updated_record : PipelineRecord
            The updated PipelineRecord object.
        """
        if 0 <= index < len(self.records):
            self.records[index] = updated_record

    def delete_record(self, index):
        """
        Author: Abhishek Aggarwal
        Deletes a pipeline record by index.
        Parameters:
        ----------
        index : int
            The index of the record to be deleted.
        """
        if 0 <= index < len(self.records):
            self.records.pop(index)

    def search_records(self, columns, values):
        """
        Search for records matching the specified criteria.

        Parameters:
        ----------
        columns : list
            The list of column names to match.
        values : list
            The list of corresponding values to match.

        Returns:
        -------
        list
            A list of PipelineRecord objects that match the criteria.
        """
        results = []
        for record in self.records:
            match = all(
                str(getattr(record, col, '')).lower() == val.lower()
                for col, val in zip(columns, values)
                if col in record.__dict__
            )
            if match:
                results.append(record)
        return results

    def generate_chart(self, attribute=None):
        """
        Generate a chart for visualizing records.
        Author: Abhishek Aggarwal
        """
        if not attribute:
            raise ValueError("An attribute must be specified for generating the chart.")

        data = [getattr(record, attribute) for record in self.records]
        plot.figure(figsize=(10, 6))

        unique_data = set(data)
        sizes = [data.count(item) for item in unique_data]
        plot.pie(sizes, labels=unique_data, autopct='%1.1f%%')
        plot.title(f'{attribute} Distribution (Pie Chart)')

        plot.show()

