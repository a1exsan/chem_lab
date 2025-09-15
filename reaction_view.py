from rdkit import Chem
from rdkit.Chem import Draw
from rdkit.Chem.Draw import rdMolDraw2D
from rdkit.Chem import rdChemReactions  # импортируем отдельно
from PIL import Image

rect_str = ''
rect_1 = 'C1[C@@](O[C@@]([H])([C@]1(OP(=O)(O)O)[H])CO)(N1C2=NC=NC(N)=C2N=C1)[H]'
rect_2 = 'C1C=CC(C2C(O)=CC3OC4=C(C5(OC(=O)C6C5=C(Cl)C(/C(/O)=N\CCCN=[N+]=[N-])=CC=6Cl)C=3C=2)C=C(C(O)=C4)C2C=CC=CC=2)=CC=1'
rect_str = f'{rect_1}.{rect_1}>>{rect_2}'

react = 'C1C=CC(C2C(O)=CC3OC4=C(C5(OC(=O)C6C5=C(Cl)C(/C(/O)=N\CCCN=[N+]=[N-])=CC=6Cl)C=3C=2)C=C(C(O)=C4)C2C=CC=CC=2)=CC=1>>C1C=CC(C2C(O)=CC3OC4=C(C5(OC(=O)C6C5=C(Cl)C(/C(/O)=N\CCCN=[N+]=[N-])=CC=6Cl)C=3C=2)C=C(C(O)=C4)C2C=CC=CC=2)=CC=1'


#rxn = rdChemReactions.ReactionFromSmarts('CC(=O)C.CC(=O)C>>CC(O)C.CC(O)C', useSmiles=True)
rxn = rdChemReactions.ReactionFromSmarts(react, useSmiles=True)

drawer = rdMolDraw2D.MolDraw2DCairo(800, 200)
drawer.SetFontSize(1.5)
drawer.DrawReaction(rxn)
drawer.FinishDrawing()

png_data = drawer.GetDrawingText()

with open('reaction.png', 'wb') as f:
    f.write(png_data)

im = Image.open('reaction.png')
im.show()