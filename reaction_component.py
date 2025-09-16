from io import BytesIO
from PIL import Image, ImageDraw
from nicegui import ui, app
import base64

from rdkit import Chem
from rdkit.Chem import Draw
from rdkit.Chem import Descriptors, rdMolDescriptors
from rdkit.Chem.Draw import rdMolDraw2D
from rdkit.Chem import rdChemReactions

import hashlib
from datetime import datetime

import random
import math

from Reactor import image_background

class reaction_viewer():
    def __init__(self):
        self.width = 1900
        self.height = 600
        self.bkg_color = '#bfbfbf'
        bkg = image_background(self.width, self.height, color=self.bkg_color)
        self.image = ui.interactive_image(f"data:image/png;base64,{bkg.background_base64}",
                                          size=(self.width, self.height), on_mouse=self.mouse_handler,
                                          events=['mousedown', 'mousemove', 'mouseup', 'click']
                                          )
        self.react_layer = self.image.add_layer()

        with ui.card().style(f'width: {self.width}px; height: {400}'):
            with ui.row():
                self.text_reagents = ui.textarea('Реагенты (SMILES)').style(f'width: {self.width//4}px; height: {300}px')
                self.text_products = ui.textarea('Продукты (SMILES)').style(f'width: {self.width//4}px; height: {300}px')
                self.text_description = ui.textarea('Описание').style(f'width: {self.width//3}px; height: {300}px; font-size: 20px;')
                ui.button('Показать', on_click=self.on_show_reaction)


    def to_dict(self):
        d = {}
        d['reagents'] = self.reagents
        d['products'] = self.products
        d['reaction'] = self.reaction
        d['description'] = self.text_description.value
        return d

    def load(self, d):
        self.reagents = d['reagents']
        self.products = d['products']
        self.reaction = d['reaction']
        self.text_reagents.value = '\n'.join(self.reagents)
        self.text_products.value = '\n'.join(self.products)
        self.text_description.value = d['description']
        self.on_show_reaction()

    def draw_reaction(self, smarts):
        rxn = rdChemReactions.ReactionFromSmarts(smarts, useSmiles=True)
        drawer = rdMolDraw2D.MolDraw2DSVG(self.width, self.height)
        drawer.DrawReaction(rxn)
        drawer.FinishDrawing()
        return drawer.GetDrawingText()

    def read_reaction(self):
        self.reagents = self.text_reagents.value.split('\n')
        self.products = self.text_products.value.split('\n')
        s_r = ''
        for i, r in enumerate(self.reagents):
            if i>0:
                s_r += f'.{r}'
            else:
                s_r = f'{r}'
        s_p = ''
        for i, p in enumerate(self.products):
            if i > 0:
                s_p += f'.{p}'
            else:
                s_p = f'{p}'
        self.reaction = f'{s_r}>>{s_p}'
        return self.reaction


    def on_show_reaction(self):
        self.react_layer.content = ''
        #print(self.read_reaction())
        svg = self.draw_reaction(self.read_reaction())
        self.react_layer.content = f'<g transform="translate({0}, {0})">{svg}</g>'
        ui.notify('Отрисовано')


    def mouse_handler(self, e):
        x, y = e.image_x, e.image_y

        if e.type == 'mousedown':
            pass

        if e.type == 'mousemove':
            pass

        if e.type == 'mouseup':
            pass

        if e.type == 'click':
            pass