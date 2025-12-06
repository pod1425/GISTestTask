class GeographicDataTable:
    def __init__(self, data: list):
        self.data: list = data[1:]
        self.header: list = data[0]

    def _process_single_row(self, row: list, start_col: int, end_col: int) -> list:
        """
        Processes single row of information as requested in the task.
        Calculates the amount of rows in a new list as the max value from start_col to end_col.
        Creates a list and populates it with copies of the row, subtracting 1 from all values in range
        each time a copy is created.
        In that copy, values bigger than 0 are replaced with 1, and less or equal to zero are replaced with 0.
        If the values in range couldnt be parsed as int, they are replaced with 0

        :param row: list containing strings. Isnt changed in the function
        :param start_col: index for where the numeric data starts
        :param end_col: index for where the numeric data ends
        :return: a list containing multiple lists with processed data
        :raises: Value error if range is invalid or out of bounds
        """
        if start_col > end_col:
            raise ValueError("Invalid range: from " + str(start_col) + " to " + str(end_col))
        if end_col > len(row) or start_col < 0:
            raise ValueError("Out of bounds for row len " + str(len(row)))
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
        :param start_col: index for where the numeric data starts
        :param end_col: index for where the numeric data ends
        :return: table of processed data
        """
        processed = []
        for row in self.data:
            processed.extend(self._process_single_row(row, start_col, end_col))
        self.data = processed
        return processed

    def get_value(self, row_index: int, column_name: str):
        """
        Returns value from a specified column in a specified row of the table
        :param row_index: index of the row
        :param column_name: name of the column as defined in table header
        :return: the value in the column from a row
        :raises: Value error if index out of bounds or column doesnt exist
        """
        if row_index < 0 or row_index > len(self.header):
            raise ValueError("Out of bounds for row len " + str(len(self.header)))

        column_index = self.header.index(column_name)

        if column_index < 0:
            raise ValueError("Column\'" + column_name + "\' doesnt exist.")
        return self.data[row_index][column_index]

