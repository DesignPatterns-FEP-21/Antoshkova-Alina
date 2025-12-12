from datatype import Datatype
from typing import List

class Row():
    def __init__(self, data: dict):
        self.data = data
        self.id = None
 
class Column:
    def __init__(self, name_: str, data_type_ : Datatype, nullable_: bool, primary_key_: bool, foreign_key_: tuple = None):
        self.name: str = name_
        self.data_type: Datatype = data_type_
        self.nullable: bool = nullable_
        self.primary_key: bool = primary_key_
        self.foreign_key: tuple = foreign_key_
        
    def validate(self, value):
        if value is None:
            if not self.nullable:
                raise ValueError(f"Дані в колонці '{self.name}' не можуть бути порожніми (NULL).")
            return True
        
        self.data_type.validate(value)
        
        return True
    
    def validate_schema_reference(self, database):
        if self.foreign_key:
            target_table_name, target_column_name = self.foreign_key
            
            if target_table_name not in database.tables:
                raise ValueError(f"Foreign key Error: Таблиця '{target_table_name}' не існує.")
            
            target_table = database.tables[target_table_name]
            if target_column_name not in target_table.columns:
                raise ValueError(f"Foreign key Error: Колонка '{target_column_name}' не існує в таблиці '{target_table_name}'.")

class Table:
    def __init__(self, name: str, columns: List[Column]):
        self.name: str = name
        self.columns: dict = {column.name: column for column in columns}
        self.rows: List[Row] = []
        self.next_id = 1
        
    def insert(self, row_data: dict):
        new_row_data = row_data.copy()
        
        for column_name, column in self.columns.items():
            value = new_row_data.get(column_name)
            
            if column.primary_key and column_name == 'id' and value is None:
                value = self.next_id
                new_row_data['id'] = self.next_id
            
            column.validate(value)
            
            if column.primary_key and value is not None:
                for row_obj in self.rows:
                    pk_value_in_row = row_obj.id if column_name == 'id' else row_obj.data.get(column_name)
                    if pk_value_in_row == value:
                        raise ValueError(f"Primary key must be unique. Duplicate value '{value}' for column '{column_name}'.")

        new_row = Row(new_row_data.copy())
        new_row.id = new_row_data.get('id', self.next_id)
        
        self.next_id = max(self.next_id, new_row.id + 1)
        
        self.rows.append(new_row)
        return new_row