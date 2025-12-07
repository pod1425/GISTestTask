import locale

class GeographicDataTable:
    """
    Represents a table of data rows. Stores its header and values separately.
    Assumes first row is always the header.
    Allows addition of multiple mappings for the data and extraction of mapped data through get_mapped_data() method
    """
    def __init__(self, data: list):
        self.data: list = data[1:]
        self.header: list = data[0]
        self.mapping: dict[str, list] = {}

    def add_data_mapping(self, key: str, mapping: list):
        """
        Adds data mapping for future usage in get_mapped_data().
        Multiple mappings can be added and used by their keys.
        Mapping elements may be tuples, each one storing the key string and type
        If mapping has types attached, during get_mapped_data() execution the elements will be typecasted accordingly

        This method does not affect self.header.

        :param key: The key by which added mapping will be referred to in future
        :param mapping: The mapping that will be added
        """
        if len(mapping) != len(self.header):
            raise ValueError(f"Mapping and header size doesn't match ({len(mapping)} and {len(self.header)})")

        normalized_mapping = [
            (m, str) if isinstance(m, str) else m
            for m in mapping
        ]

        self.mapping[key] = normalized_mapping

    def get_mapped_data(self, mapping_key) -> list[dict]:
        """
        Maps raw table data to one of saved mappings referred to by mapping_key.
        Applies type conversion if types are stored in the mapping

        :param mapping_key: Key for the mapping that is used
        :return: List of dictionaries, where each dict is a single row mapped to choosen mapping
        """
        if mapping_key not in self.mapping:
            raise ValueError(f"No key {mapping_key} in added mappings found")

        current_mapping = self.mapping[mapping_key]
        mapped_data: list[dict] = []

        for data_point in self.data:
            row_dict = {}
            for (field_name, field_type), value in zip(current_mapping, data_point):
                try:
                    if field_type is float and isinstance(value, str):
                        value = value.replace(',', '.')

                    row_dict[field_name] = field_type(value)
                except (ValueError, TypeError):
                    if field_type in (int, float):
                        row_dict[field_name] = 0
                    elif field_type is str:
                        row_dict[field_name] = ""
                    else:
                        row_dict[field_name] = None
            mapped_data.append(row_dict)

        return mapped_data


    def _process_single_row(self, row: list, start_col: int, end_col: int) -> list:
        """
        Processes single row of information as requested in the task:
            Calculates the amount of rows in a new list as the max value from start_col to end_col.
            Creates a list and populates it with copies of the row, subtracting 1 from all values in range
            each time a copy is created.
            In that copy, values bigger than 0 are replaced with 1, and less or equal to zero are replaced with 0.
            If the values in range couldnt be parsed as int, they are replaced with 0

        :param row: List containing strings. Isnt changed in the function
        :param start_col: Index for where the numeric data starts
        :param end_col: Index for where the numeric data ends
        :return: A list containing multiple lists with processed data
        :raises: Value error if range is invalid or out of bounds
        """
        if start_col > end_col:
            raise ValueError(f"Invalid range: from {str(start_col)} to {str(end_col)}")
        if end_col > len(row) or start_col < 0:
            raise ValueError(f"Out of bounds for row len {str(len(row))}")
        new_rows = []
        amount = max(int(x) for x in row[start_col:end_col])
        if amount <= 1:
            return [row]
        temp_row = row.copy()
        for i in range(amount):
            new_rows.append(row.copy())
            for j in range(start_col, end_col):
                try:
                    new_rows[i][j] = 1 if int(temp_row[j]) > 0 else 0
                except ValueError:
                    new_rows[i][j] = 0
                temp_row[j] = int(temp_row[j]) - 1
        return new_rows

    def process_data(self, start_col: int, end_col: int):
        """
        Processes the table stored in self.data using _process_single_row() on every row.
        Replaces old self.data with new processed data
        :param start_col: Index for where the numeric data starts
        :param end_col: Index for where the numeric data ends
        :return: Table of processed data
        """
        processed = []
        for row in self.data:
            processed.extend(self._process_single_row(row, start_col, end_col))
        self.data = processed
        return processed

    def get_value(self, row_index: int, column_name: str):
        """
        Returns value from a specified column in a specified row of the table
        :param row_index: Index of the row
        :param column_name: Name of the column as defined in table header
        :return: The value in the column from a row
        :raises: Value error if index out of bounds or column doesnt exist
        """
        if row_index < 0 or row_index > len(self.header):
            raise ValueError(f"Out of bounds for row len {str(len(self.header))}")

        column_index = self.header.index(column_name)

        if column_index < 0:
            raise ValueError(f"Column \'{column_name}\' doesnt exist.")
        return self.data[row_index][column_index]
