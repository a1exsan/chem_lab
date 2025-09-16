import datetime
import json
from uny_db_driver import uny_litebase
from nicegui import ui, app
from reaction_component import reaction_viewer
from doc_dialogs import open_doc_dialog


class chemlab_element():
    def __init__(self):
        self.data = {}
        self.data['ui'] = None
        self.data['type'] = 'text'

    def dump_json(self):
        if self.data['type'] == 'text':
            return {'data': self.data['ui'].value, 'type': 'text'}
        elif self.data['type'] == 'react':
            return {'data': self.data['ui'].to_dict(), 'type': 'react'}


class chemlab_document():
    def __init__(self):
        self.document_id = -1
        self.Name = 'Document'
        self.item_list = []
        self.width = 1800
        self.container = None
        self.db_name = app.storage.general.get('doc_db_name')

    def on_add_text_element(self):
        elem = chemlab_element()
        with self.container:
            elem.data['type'] = 'text'
            elem.data['ui'] = ui.textarea(label='текстовое поле').style(f'width: {self.width}px; height: {400}px; font-size: 20px;')
        self.item_list.append(elem)

    def on_add_react_element(self):
        elem = chemlab_element()
        with self.container:
            elem.data['type'] = 'react'
            elem.data['ui'] = reaction_viewer()
        self.item_list.append(elem)

    def check_document_in_base(self, db, data):
        if self.document_id != -1:
            ret = db.get_all_tab_data_by_keys('docs', 'id', self.document_id)
        else:
            ret = []
        return len(ret) == 0, ret

    def save_document(self):
        out = []
        for item in self.item_list:
            out.append(item.dump_json())
        data = json.dumps(out)
        db = uny_litebase(self.db_name)
        ctrl, ret = self.check_document_in_base(db, data)
        if ctrl:
            db.insert_data('docs', [
            self.Name,
            datetime.datetime.now().date().strftime('%d.%m.%Y'),
            datetime.datetime.now().date().strftime('%d.%m.%Y'),
            '%d.%m.%Y',
            app.storage.user.get('user'),
            data
            ])
            ui.notify('Сохранен')
        else:
            db.update_data(tab_name='docs',
                           id=ret[0][0],
                           name_list=['up_date', 'user', 'obj_json'],
                           value_list=[datetime.datetime.now().date().strftime('%d.%m.%Y'),
                                       app.storage.user.get('user'),
                                       data
                                       ])
            ui.notify('Обновлен успешно')


    def load_document(self, id):
        self.document_id = id
        db = uny_litebase(self.db_name)
        ret = db.get_all_tab_data_by_keys('docs', 'id', id)
        out = {}
        if len(ret) > 0:
            out['name'] = ret[0][1]
            out['creation_date'] = ret[0][2]
            out['up_date'] = ret[0][3]
            out['format'] = ret[0][4]
            out['user'] = ret[0][5]
            out['obj_json'] = json.loads(ret[0][6])
            self.Name = out['name']
            for item in out['obj_json']:
                if item['type'] == 'text':
                    self.on_add_text_element()
                    self.item_list[-1].data['ui'].value = item['data']
                elif item['type'] == 'react':
                    self.on_add_react_element()
                    self.item_list[-1].data['ui'].load(item['data'])
        return out

class chemlab_page_model():
    def __init__(self):
        self.document_id = 1
        self.empty_doc = chemlab_document()
        self.width = 2000
        self.height = 1400
        self.open_dialog = open_doc_dialog()
        self.open_dialog.on_open_event = self.on_load_doc_event

        with ui.card().style(f'width: {self.width}px; height: {self.height}px'):
            with ui.button(icon='menu'):
                with ui.menu():
                    ui.menu_item('Создать документ', on_click=self.on_create_new_doc)
                    ui.menu_item('Сохранить документ', on_click=self.on_save_document)
                    ui.menu_item('Загрузить документ', on_click=self.on_load_document)
                    with ui.menu_item('Option 3', auto_close=False):
                        with ui.item_section().props('side'):
                            ui.icon('keyboard_arrow_right')
                        with ui.menu().props('anchor="top end" self="top start" auto-close'):
                            ui.menu_item('Sub-option 1')
                            ui.menu_item('Sub-option 2')
                            ui.menu_item('Sub-option 3')
            with ui.row():
                self.doc_name_input = ui.input(label='Назание', placeholder='Empty',
                                           on_change=self.on_change_doc_name).style('width: 400px; font-size: 18px;')
                self.doc_creation_date = ui.input(label='Дата создания').style('width: 400px')
            with ui.row():
                self.add_text_btn = ui.button('Добавить текст',
                                              on_click=self.empty_doc.on_add_text_element).style('width: 200px')
                self.add_reaction_btn = ui.button('Добавить реакцию',
                                              on_click=self.empty_doc.on_add_react_element).style('width: 200px')
            with ui.scroll_area().style(f'width: {self.width}px; height: {self.height}px') as self.doc_ui_list:
                self.container = ui.column()

        self.empty_doc.container = self.container

    def on_change_doc_name(self, e):
        self.empty_doc.Name = e.value

    def on_save_document(self):
        self.empty_doc.save_document()

    def on_load_doc_event(self, id):
        self.document_id = id
        data = self.empty_doc.load_document(self.document_id)
        self.doc_name_input.value = self.empty_doc.Name
        self.doc_creation_date.value = data['creation_date']

    def on_load_document(self):
        self.on_create_new_doc()
        self.open_dialog.update_rowdata()
        self.open_dialog.dialog.open()

    def on_create_new_doc(self):
        self.empty_doc.Name = ''
        self.empty_doc.document_id = -1
        self.empty_doc.item_list = []
        self.container.clear()




