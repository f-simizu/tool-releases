import os

def save_protocol_file(file_path: str, rows: list[list[str]]) -> None:
    """
    Writes a data list from memory to a file following a defined protocol format.

    Args:
        file_path (str): The destination file path.
        rows (list[list[str]]): A list of data rows (each element follows [Status, Type, Value...]).
    """
    delimiter = "|"
    max_col = 0

    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            for i, row in enumerate(rows):
                # Minimum check to prevent index out-of-bounds errors
                if len(row) < 2:
                    continue

                row_type = row[1]

                # LABEL: Output header row
                if row_type == "LABEL":
                    if i != 0:
                        f.write("[[@E]]\n")
                    f.write(f"[[@H]]{row[2]}\n")

                # SPLITER: Set delimiter
                elif row_type == "SPLITER":
                    delimiter = row[2]
                    f.write(f"[[@D]]{delimiter}\n")

                # FIELD: Field definition (determines column count)
                elif row_type == "FIELD":
                    field_parts = []
                    current_max = 0
                    for x in range(2, len(row)):
                        if not row[x].strip():  # If blank or empty string
                            current_max = x - 1
                            break
                        else:
                            field_parts.append(row[x])
                    else:
                        # Executed if the loop finished without breaking
                        current_max = len(row) - 1
                    
                    max_col = current_max
                    # Write field row using the current delimiter
                    f.write("[[@F]]" + delimiter.join(field_parts) + "\n")

                # REC: Output record data
                elif row_type == "REC":
                    # Check if the row contains actual data
                    if any(str(cell).strip() for cell in row):
                        # Extract and join elements based on max_col
                        # Based on original logic, target index 2 up to max_col
                        record_elements = []
                        for x in range(2, min(len(row), max_col + 1)):
                            record_elements.append(row[x])
                        
                        f.write("[@R]" + delimiter.join(record_elements) + "\n")

            # Final termination marker
            if rows:
                f.write("[[@E]]\n")

        print(f"Successfully saved: {file_path}")

    except Exception as e:
        # In Python, it is standard to raise an exception or output error messages instead of using MessageBox
        print(f"Error occurred whilst writing: {e}")
        raise
