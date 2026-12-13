import re

def parse_protocol(full_text: str, sw: bool) -> list[list[str]]:
    """
    Parses text in protocol format.

    Design Policy:

    Skips lines containing only whitespace to remove structural noise.
    In the event of data inconsistency, automatic completion is not performed; instead,
    the original line is returned along with an "NG" status. 
    This facilitates manual correction and prevents black-box behavior.
    In special split mode (sw=False), even if consecutive delimiters appear at the end of a line, 
    they are processed by merging them into the final element based on the specified number of columns.

    Copyright © 2026 f.simizu All rights reserved.
    """
    result_list = []
    field_count = 0
    expected_field_count = 0
    current_splitter = "|"

    # Definition of a constant
    TAG_H = "[[@H]]"
    TAG_E = "[[@E]]"
    TAG_R = "[[@R]]"
    TAG_F = "[[@F]]"
    TAG_D = "[[@D]]"

    try:
        # 1. Split into blocks using [[@H]]
        blocks = [b for b in full_text.split(TAG_H) if b]

        for block in blocks:
            # 2. Identify the end of a block using [[@E]]
            parts = block.split(TAG_E)
            if not parts:
                continue

            lines = re.split(r'\r\n|\r|\n', parts[0])
            is_first_line_of_block = True

            for line in lines:
                trimmed_line = line.strip()
                
                # Skip lines containing only spaces
                if not trimmed_line:
                    continue

                # A. [Label row]
                if (is_first_line_of_block and 
                    not any(trimmed_line.startswith(t) for t in [TAG_R, TAG_D, TAG_F])):
                    
                    label_name = trimmed_line
                    if ":" in label_name:
                        label_name = label_name.split(":", 1)[1].strip()
                    result_list.append(["OK", "LABEL", label_name])
                    is_first_line_of_block = False
                    continue

                # B. [Line specifying the delimiter]
                elif (trimmed_line.startswith(TAG_D) or 
                      (":" in trimmed_line and current_splitter is None)):
                    
                    content = ""
                    if trimmed_line.startswith(TAG_D):
                        content = trimmed_line[len(TAG_D):].strip()
                    else:
                        content = trimmed_line.split(":", 1)[1].strip()
                    
                    current_splitter = content
                    result_list.append(["OK", "SPLITER", content])
                    is_first_line_of_block = False
                    continue

                # C. [Field definition line]
                elif (trimmed_line.startswith(TAG_F) or "FIELD:" in trimmed_line):
                    content_part = ""
                    if trimmed_line.startswith(TAG_F):
                        content_part = trimmed_line[len(TAG_F):].strip()
                    else:
                        content_part = trimmed_line.replace("FIELD:", "").strip()

                    fields = [f.strip() for f in content_part.split(current_splitter)]
                    field_count = len(fields)
                    expected_field_count = field_count
                    
                    result_list.append(["OK", "FIELD"] + fields)
                    is_first_line_of_block = False

                # D. [Record row]
                elif trimmed_line.startswith(TAG_R):
                    try:
                        content = trimmed_line[len(TAG_R):].strip()
                        
                        if sw:
                            # Normal Split Mode
                            fields = [f.strip() for f in content.split(current_splitter)]
                            if len(fields) != expected_field_count:
                                # If the number of columns does not match, 
                                # the original row is returned as an error without being processed.
                                result_list.append(["NG", trimmed_line])
                            else:
                                result_list.append(["OK", "REC"] + fields)
                        else:
                            # Special Split Mode (allows the final element to contain a delimiter)
                            target_count = field_count
                            all_parts = [p.strip() for p in content.split(current_splitter)]
                            
                            if target_count <= 1:
                                result_list.append(["OK", "REC", content])
                            elif len(all_parts) >= target_count:
                                # Treat the first specified number of items individually, 
                                # and combine the rest into a single item at the end
                                fields = all_parts[:target_count - 1]
                                remaining = current_splitter.join(all_parts[target_count - 1:])
                                fields.append(remaining)
                                result_list.append(["OK", "REC"] + fields)
                            else:
                                # If there are not enough columns, do not use auto-completion; 
                                # instead, return the original row as an error.
                                result_list.append(["NG", trimmed_line])

                    except Exception:
                        # If an exception occurs, 
                        # retain the data as it is without processing it
                        result_list.append(["NG", trimmed_line])

                # E. [Unknown line]
                else:
                    result_list.append(["NG", trimmed_line])

    except Exception as e:
        result_list.append(["NG", f"Error: {str(e)}"])

    return result_list
