
from table_factory import TableFactory
from schema_parser import SchemaParser
from query import SimpleQuery
from table import Table

class SingletonMeta(type):
    _instances = {}
    
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]


class Database(metaclass=SingletonMeta):
    
    def __init__(self, name="default"):
        if not hasattr(self, '_initialized'):
            self.name = name
            self.tables: dict[str, Table] = {} 
            self._initialized = True
    
    def create_table_with_factory(self, name: str, schema_dict: dict) -> Table:
        parser = SchemaParser()
        table_name, columns = parser.parse(schema_dict)
        
        if table_name != name:
            raise ValueError(f"Ім'я таблиці в схемі '{table_name}' не відповідає очікуваному імені '{name}'.")
            
        factory = TableFactory()
        new_table = factory.create_table(name, columns, self) 
        
        self.tables[name] = new_table
        return new_table
        
    def get_table(self, table_name: str) -> Table:
        if table_name not in self.tables:
            raise ValueError(f"Таблиця '{table_name}' не знайдена в базі даних.")
        return self.tables[table_name]

    def query(self, table_name: str) -> SimpleQuery:
        table = self.get_table(table_name)
        return SimpleQuery(table)

    def insert_row(self, table_name: str, row_data: dict):
        table = self.get_table(table_name)
        
        for column_name, column in table.columns.items():
            value = row_data.get(column_name)
            
            if column.foreign_key and value is not None:
                target_table_name, target_column_name = column.foreign_key
                
                if target_table_name not in self.tables:
                    raise ValueError(f"Foreign key constraint error: Target table '{target_table_name}' does not exist.")
                    
                target_table = self.get_table(target_table_name)
                
                fk_exists = False
                for row_obj in target_table.rows:
                    if target_column_name == 'id':
                        target_value = row_obj.id
                    else:
                        target_value = row_obj.data.get(target_column_name)

                    if target_value == value:
                        fk_exists = True
                        break
                
                if not fk_exists:
                    raise ValueError(f"Foreign key constraint violation: Value '{value}' in '{column_name}' of '{table_name}' references non-existent row in '{target_table_name}.{target_column_name}'.")

        return table.insert(row_data)