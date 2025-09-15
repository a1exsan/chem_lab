import datetime
from datetime import timedelta
import sqlite3
import pandas as pd
import json

class uny_litebase():
    def __init__(self, base_name, path='./database'):
        self.path = path
        self.base_name = f'{self.path}/{base_name}'
        self.tables = {}

    def dict_to_text(self, dd):
        return json.dumps(dd)

    def text_to_dict(self, text):
        #print(text)
        return json.loads(text)

    def df_to_text(self, dataframe):
        return json.dumps(dataframe.to_dict('records'))

    def text_to_df(self, text):
        return pd.DataFrame(json.loads(text))

    def add_item(self, tab_name, item_name, item_type):
        if tab_name not in list(self.tables.keys()):
            self.tables[tab_name] = {'items': [], 'types': []}

        self.tables[tab_name]['items'].append(item_name)
        self.tables[tab_name]['types'].append(item_type)

    def create_tables(self):
        db = sqlite3.connect(self.base_name)
        cursor = db.cursor()

        for tab_name in list(self.tables.keys()):
            #print(tab_name)
            s = 'id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL, '
            for item_, type_ in zip(self.tables[tab_name]['items'], self.tables[tab_name]['types']):
                s += f'{item_} {type_}, '
            #print(s)
            #print(s[:-2])
            cursor.execute(f"""DROP TABLE IF EXISTS {tab_name}""")
            #print(f""" CREATE TABLE {tab_name} ({s[:-2]}) """)
            cursor.execute(f""" CREATE TABLE {tab_name} ({s[:-2]}) """)

        db.commit()
        db.close()

    def get_all_tables_name(self):
        db = sqlite3.connect(self.base_name)
        cursor = db.cursor()
        cursor.execute(f"SELECT name FROM sqlite_master WHERE type='table'")
        results = cursor.fetchall()
        db.close()
        return results

    def get_table_col_names(self, tab_name):
        db = sqlite3.connect(self.base_name)
        cursor = db.cursor()
        cursor.execute(f'SELECT * FROM {tab_name}')
        db.close()
        return [description[0] for description in cursor.description]

    def insert_data(self, tab_name, value_list):
        status = 'ok'
        try:
            connection = sqlite3.connect(self.base_name)
            cursor = connection.cursor()

            s = f'INSERT INTO {tab_name} ( '
            t = ' VALUES ('
            for value, column in zip(value_list, self.get_table_col_names(tab_name)[1:]):
                s += f"{column}, "
                t += f"?, "
            s, t = s[:-2] + ')', t[:-2] + ')'
            #print(s+t)
            cursor.execute(s + t, tuple(value_list))

            connection.commit()
        except Exception as e:
            connection.rollback()
            status = f'error {e}'
        finally:
            connection.close()
        return cursor.lastrowid, status

    def control_exist(self, tab_name, field_name, value):
        connection = sqlite3.connect(self.base_name)
        cursor = connection.cursor()

        cursor.execute(f'SELECT * FROM {tab_name} WHERE {field_name} = ?', [value])

        results = cursor.fetchall()
        connection.close()
        if len(results) > 0:
            return True
        else:
            return False

    def update_data(self, tab_name, id, name_list, value_list):
        status = 'ok'
        try:
            connection = sqlite3.connect(self.base_name)
            cursor = connection.cursor()

            s = f'UPDATE {tab_name} SET '
            for value, column in zip(value_list, name_list):
                s += f"{column} = ?, "
            s = s[:-2]
            s += 'WHERE id = ?'
            #print(s+t)
            value_list.append(id)
            cursor.execute(s, tuple(value_list))

            connection.commit()
        except Exception as e:
            connection.rollback()
            status = f'error {e}'
        finally:
            connection.close()
        return cursor.lastrowid, status

    def delete_row(self, tab_name, id):
        status = 'ok'
        try:
            connection = sqlite3.connect(self.base_name)
            cursor = connection.cursor()

            s = f'DELETE FROM {tab_name} WHERE id = ?'
            cursor.execute(s, (id,))

            connection.commit()
        except Exception as e:
            connection.rollback()
            status = f'error {e}'
        finally:
            connection.close()
        return status

    def get_all_tab_data(self, tab_name):
        connection = sqlite3.connect(self.base_name)
        cursor = connection.cursor()

        cursor.execute(f'SELECT * FROM {tab_name}')

        results = cursor.fetchall()
        connection.close()

        return results

    def get_last_record_data(self, tab_name):
        connection = sqlite3.connect(self.base_name)
        cursor = connection.cursor()

        cursor.execute(f'SELECT * FROM {tab_name} ORDER BY rowid DESC LIMIT 1')

        results = cursor.fetchall()
        connection.close()

        return results

    def get_all_tab_data_by_keys(self, tab_name, item_name, item_value):
        connection = sqlite3.connect(self.base_name)
        cursor = connection.cursor()

        cursor.execute(f'SELECT * FROM {tab_name} WHERE {item_name} = ?', [item_value])

        results = cursor.fetchall()
        connection.close()

        return results


def create(tab_name):
    db = sqlite3.connect('test_1.db')
    cursor = db.cursor()

    cursor.execute(f"""DROP TABLE IF EXISTS {tab_name}""")
    cursor.execute(f""" CREATE TABLE {tab_name}(
        id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    	pos_name VARCHAR(255),
    	unicode VARCHAR(255),
    	units VARCHAR(255),
    	description text,
    	lower_limit INTEGER
    )
        """)

    db.commit()
    db.close()



def create_document_content_table():
    db = uny_litebase('lab_docs_1.db')

    db.add_item('docs', 'name', 'VARCHAR(255)')
    db.add_item('docs', 'creation_date', 'VARCHAR(255)')
    db.add_item('docs', 'up_date', 'VARCHAR(255)')
    db.add_item('docs', 'format', 'VARCHAR(255)')
    db.add_item('docs', 'user', 'text')
    db.add_item('docs', 'obj_json', 'text')

    db.create_tables()


def show_all_tabs():
    db = uny_litebase('lab_docs_1.db')
    print(db.get_table_col_names('docs'))
    data = db.get_all_tab_data('docs')
    for r in data:
        print(r)



if __name__ == '__main__':
    show_all_tabs()
    #create_document_content_table()