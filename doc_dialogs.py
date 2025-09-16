from nicegui import app, ui
from uny_db_driver import uny_litebase

class open_doc_dialog():
    def __init__(self):

        self.db_name = app.storage.general.get('doc_db_name')

        self.update_rowdata()

        #print(self.rowdata)

        colDefs = [
            {"field": "id", 'editable': False},
            {"field": "name", 'editable': False},
            {"field": "creation_date", 'editable': False},
            {"field": "up_date", 'editable': False},
            {"field": "user", 'editable': False}
        ]

        with ui.dialog() as self.dialog:
            with ui.card().style('width: auto; max-width: none;'):
                self.grid = ui.aggrid(
                    {
                        'columnDefs': colDefs,
                        'rowData': self.rowdata,
                        'rowSelection': 'multiple',
                        "pagination": True,
                        "enterNavigatesVertically": True,
                        "enterNavigatesVerticallyAfterEdit": True,
                        "singleClickEdit": True,
                        # "enableRangeSelection": True,
                    },
                    theme='Material').style(f'width: {1000}px; height: {800}px').classes(add='ag-theme-quartz')

                with ui.row():
                    self.open_button = ui.button('Открыть', on_click=self.on_open)
                    ui.button('Отмена', on_click=self.on_close)

    def on_close(self):
        self.dialog.close()

    def on_open_event(self, data):
        print(data)

    async def on_open(self):
        selRows = await self.grid.get_selected_rows()
        self.on_open_event(int(selRows[0]['id']))
        self.dialog.close()

    def update_rowdata(self):
        db = uny_litebase(self.db_name)
        ret = db.get_all_tab_data('docs')
        self.rowdata = []
        for row in ret:
            d = {}
            d['id'] = row[0]
            d['name'] = row[1]
            d['creation_date'] = row[2]
            d['up_date'] = row[3]
            d['user'] = row[5]
            self.rowdata.append(d)