from nicegui import ui, app
from lab_manager import chemlab_page_model

app.storage.general['doc_db_name'] = 'lab_docs_1.db'

@ui.page('/')
def index():
    app.storage.user['user'] = 'owner'
    main_page = chemlab_page_model()


ui.run(storage_secret='Chemlab_app_1', title='ChemLab', favicon="static/favicon.ico", port=8085)