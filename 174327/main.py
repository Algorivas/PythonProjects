#empezar a crear smartnotes
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QListWidget, QLineEdit, QTextEdit, QInputDialog, QHBoxLayout, QVBoxLayout, QFormLayout
import json


app = QApplication([])
notes = []


'''INTERFAZ DE LA APLICACIÓN'''
#Parámetros de la ventana
notes_win = QWidget()
notes_win.setWindowTitle('Smart Notes')
notes_win.resize(800,600)

#Widgets

#lista de notas
list_notes_label = QLabel('Lista de notas')
list_notes = QListWidget()
button_create_note = QPushButton('Crear nota')
button_del_note = QPushButton('Eliminar nota')
button_save_note = QPushButton('Guardar nota')

#lista de etiquetas
list_tags_label = QLabel('Lista de etiquetas')
list_tags = QListWidget() 
field_tag = QLineEdit('')
field_tag.setPlaceholderText('Ingresar etiqueta...')
button_add = QPushButton('Añadir a la nota')
button_del = QPushButton('Eliminar etiqueta de nota')
button_search = QPushButton('Buscar nota por etiqueta')

#area de texto a la izquierda 
field_text = QTextEdit()

#organizar los widgets para el diseño

#diseño principal
layout_notes = QHBoxLayout()

#parte izquierda
col1 = QVBoxLayout()
col1.addWidget(field_text)

#parte derecha arriba
col2 = QVBoxLayout()
col2.addWidget(list_notes_label)
col2.addWidget(list_notes)
row1 = QHBoxLayout()
row1.addWidget(button_create_note)
row1.addWidget(button_del_note)
row2 = QHBoxLayout()
row2.addWidget(button_save_note)
col2.addLayout(row1)
col2.addLayout(row2)

#parte derecha abajo
col2.addWidget(list_tags_label)
col2.addWidget(list_tags)
col2.addWidget(field_tag)
row3 = QHBoxLayout()
row3.addWidget(button_add)
row3.addWidget(button_del)
row4 = QHBoxLayout()
row4.addWidget(button_search)
col2.addLayout(row3)
col2.addLayout(row4)

layout_notes.addLayout(col1)
layout_notes.addLayout(col2)

notes_win.setLayout(layout_notes)

'''FUNCIONALIDAD DE LA APP'''
def show_note():
    #obtenemos el texto de la nota con el título  y lo mostramos en el campo de editar
    key = list_notes.selectedItems()[0].text()
    for note in notes:
        if note[0] == key:
            field_text.setText(note[1])
            list_tags.clear()
            list_tags.addItems(note[2])


list_notes.itemClicked.connect(show_note)

def add_note():
    note_name, ventana = QInputDialog.getText(notes_win, 'Añadir nota', 'Nombre de la nota:')
    if ventana and note_name != "":
        note = list()
        note = [note_name,"",[]]
        notes.append(note)
        list_notes.addItem(note[0])
        list_tags.addItems(note[2])
        with open(str(len(notes)-1)+'.txt', 'w') as file:
            file.write(note[0]+'\n')


button_create_note.clicked.connect(add_note)

def save_note():
    if list_notes.selectedItems():
        clave = list_notes.selectedItems()[0].text()
        indice = 0
        for note in notes:
            if note[0] == clave:
                note[1] = field_text.toPlainText()
                with open(str(indice)+'.txt','w') as file:
                    file.write(note[0]+'\n')
                    file.write(note[1]+'\n')
                    for tag in note[2]:
                        file.write(tag+ ' ')
                    file.write('\n')
            indice +=1
    else:
        print('No has seleccionado la nota que quieres guardar') 
               
button_save_note.clicked.connect(save_note)    


#ejecutar la app
notes_win.show()

name = 0 
note = []
while True:
    filename = str(name)+'.txt'
    try:
        with open(filename, 'r', encoding = 'utf-8') as file:
            for line in file:
                line = line.replace('\n', '')
                note.append(line)
        tags = note[2].split(' ')
        note[2] = tags

        notes.append(note)
        note = []
        name+=1
    except IOError:
        break

for note in notes:
    list_notes.addItem(note[0])
app.exec_()