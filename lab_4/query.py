from table import Row
from typing import List, Any

class SimpleQuery:
    
    def __init__(self, table):
        self.table = table
        self.selected_columns = None
        self.filter_conditions = []

    def select(self, columns: List[str]):
        self.selected_columns = columns
        return self

    def where(self, column: str, operator: str, value: Any):
        self.filter_conditions.append((column, operator, value))
        return self

    def execute(self) -> List[Row]:
        results = []
        
        filtered_rows_data = []
        for row_obj in self.table.rows:
            row = row_obj.data.copy()
            if row_obj.id is not None:
                row['id'] = row_obj.id 
                
            matches_all_conditions = True
            for column, operator, value in self.filter_conditions:
                row_value = row.get(column)
                
                if operator == "=" and row_value != value:
                    matches_all_conditions = False
                    break
                elif operator == ">" and not (row_value > value):
                    matches_all_conditions = False
                    break
                elif operator == "<" and not (row_value < value):
                    matches_all_conditions = False
                    break
                elif operator == ">=" and not (row_value >= value):
                    matches_all_conditions = False
                    break
                elif operator == "<=" and not (row_value <= value):
                    matches_all_conditions = False
                    break
                elif operator == "!=" and row_value == value:
                    matches_all_conditions = False
                    break
            
            if matches_all_conditions:
                filtered_rows_data.append(row)
        
        for row in filtered_rows_data:
            if self.selected_columns:
                new_row_data = {col: row[col] for col in self.selected_columns if col in row.keys()}
                results.append(Row(new_row_data))
            else:
                results.append(Row(row)) 
                
        return results