from table import Column, Table
from typing import List

class TableFactory:
    
    def create_table(self, name: str, columns_list: List[Column], database):
        
        for column in columns_list:
            if column.foreign_key:
                column.validate_schema_reference(database)
            
        new_table = Table(name, columns_list)
        
        return new_table