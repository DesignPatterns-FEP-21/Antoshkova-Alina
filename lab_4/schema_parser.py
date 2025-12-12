from typing import List
from table import Column
from datatype import Integer, Boolean, String, Date

def identify_datatype( type_ : str, column_dict):
    if type_ == 'int':
        return Integer()
    elif type_ == 'string':
        return String(column_dict['max_length'])
    elif type_ == 'bool':
        return Boolean()
    elif type_ == "date":
        return Date()

class SchemaParser:
    
    def parse(self, schema_dict: dict):
        table_name: str = schema_dict["name"]
        columns: List[Column] = []
        
        datatype_map = {
            'int': Integer,
            'string': lambda col: String(col['max_length']),
            'bool': Boolean,
            'date': Date
        }
        
        for column in schema_dict["columns"]:
            name = column.get('name')
            nullable = column.get('nullable', True)
            prim_key = column.get('primary_key', False)
            type_str = column["type"]
            
            datatype_cls = datatype_map.get(type_str)
            
            if datatype_cls is None:
                raise ValueError(f"Невідомий тип даних: {type_str}")
            
            if callable(datatype_cls) and type_str == 'string':
                datatype = datatype_cls(column)
            else:
                datatype = datatype_cls()

            if "foreign_key" in column:
                fk_data = column["foreign_key"]
                if isinstance(fk_data, dict) and "table" in fk_data and "column" in fk_data:
                    foreign_key = (fk_data["table"], fk_data["column"])
                elif isinstance(fk_data, tuple) and len(fk_data) == 2:
                    foreign_key = fk_data
                else:
                    raise ValueError(f"Некоректний формат foreign_key для колонки '{name}'.")
            else:
                foreign_key = None
                
            new_column = Column(name, datatype, nullable, prim_key, foreign_key)
            columns.append(new_column)
            
        return table_name, columns