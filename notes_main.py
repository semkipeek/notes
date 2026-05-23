import PyQt5
from PyQt5.QtWidgets import QPushButton, QLabel, QRadioButton, QVBoxLayout, QWidget, QApplication, QHBoxLayout, QMessageBox, QLineEdit, QTextEdit, QListWidget, QPushButton, QInputDialog
import json

app = QApplication([])
wind = QWidget()
wind.setWindowTitle('Умные заметки')
wind.setFixedSize(1000, 800)

'''notes = {
    'Новая заметка': {
        'текст': 'Добро пожаловать в приложение Умные заметки',
        'теги': ['Умные заметки']
    }
}'''

'''with open('notes_data.json', 'w', encoding = 'utf-8') as file:
    json.dump(notes, file, ensure_ascii = False, sort_keys = True)'''

zam = QTextEdit()
zamtxt = QLabel('Список заметок')
zamlist = QListWidget()
zamadd = QPushButton('Добавить заметку')
zamdel = QPushButton('Удалить заметку')
zamsave = QPushButton('Сохранить заметку')

tegtxt = QLabel('Список тегов')
teglist = QListWidget()
teg = QLineEdit()
tegadd = QPushButton('Добавить тег')
tegdel = QPushButton('Удалить тег')
tegfind = QPushButton('Искать заметки по тегу')

main_layout = QHBoxLayout()
vlayout1 = QVBoxLayout()
vlayout2 = QVBoxLayout()

hlayout1 = QHBoxLayout()
hlayout2 = QHBoxLayout()
hlayout3 = QHBoxLayout()
hlayout4 = QHBoxLayout()

vlayout1.addWidget(zam)
vlayout2.addWidget(zamtxt)
vlayout2.addWidget(zamlist)
hlayout1.addWidget(zamadd)
hlayout1.addWidget(zamdel)
hlayout2.addWidget(zamsave)
vlayout2.addLayout(hlayout1)
vlayout2.addLayout(hlayout2)

vlayout2.addWidget(tegtxt)
vlayout2.addWidget(teglist)
vlayout2.addWidget(teg)
hlayout3.addWidget(tegadd)
hlayout3.addWidget(tegdel)
hlayout4.addWidget(tegfind)
vlayout2.addLayout(hlayout3)
vlayout2.addLayout(hlayout4)

main_layout.addLayout(vlayout1)
main_layout.addLayout(vlayout2)
wind.setLayout(main_layout)

with open('notes_data.json', 'r', encoding = 'utf-8') as file:
    notes = json.load(file)

zamlist.addItems(notes)

def f_zamshow():
    name = zamlist.selectedItems()[0].text()
    zam.setText(notes[name]['текст'])
    teglist.clear()
    teglist.addItems(notes[name]['теги'])

def f_zamadd():
    zamname, ok = QInputDialog.getText(wind, 'Добавить заметку', 'Введите название:')
    if ok and zamname !='':
        notes[zamname] = {'теги': [], 'текст': ''}
        zamlist.addItem(zamname)
        teglist.addItems(notes[zamname]['теги'])
        with open('notes_data.json', 'w', encoding = 'utf-8') as file:
            json.dump(notes, file, ensure_ascii = False, sort_keys = True)

def f_zamdel():
    if zamlist.selectedItems():
        zamname = zamlist.selectedItems()[0].text()
        del notes[zamname]
        with open('notes_data.json', 'w', encoding = 'utf-8') as file:
            json.dump(notes, file, ensure_ascii = False, sort_keys = True)
        zam.setText('')
        zamlist.clear()
        teglist.clear()
        zamlist.addItems(notes)

def f_zamsave():
    if zamlist.selectedItems():
        zamtext = zam.toPlainText()
        zamname = zamlist.selectedItems()[0].text()
        notes[zamname]['текст'] = zamtext
        with open('notes_data.json', 'w', encoding = 'utf-8') as file:
            json.dump(notes, file, ensure_ascii = False, sort_keys = True)

def f_tegadd():
    if zamlist.selectedItems():
        zamname = zamlist.selectedItems()[0].text()
        tegname = teg.text()
        if not tegname in notes[zamname]['теги']:
            notes[zamname]['теги'].append(tegname)
            teglist.addItem(tegname)
            teg.clear()
            with open('notes_data.json', 'w', encoding = 'utf-8') as file:
                json.dump(notes, file, ensure_ascii = False, sort_keys = True)

def f_tegdel():
    if zamlist.selectedItems():
        zamname = zamlist.selectedItems()[0].text()
        tegname = teglist.selectedItems()[0].text()
        notes[zamname]['теги'].remove(tegname)
        teglist.clear()
        teglist.addItems(notes[zamname]['теги'])
        with open('notes_data.json', 'w', encoding = 'utf-8') as file:
            json.dump(notes, file, ensure_ascii = False, sort_keys = True)

def f_tegfind():
    tegname = teg.text()
    if tegfind.text() == 'Искать заметки по тегу' and tegname:
        notes_filtered = {}
        for note in notes:
            if tegname in notes[note]['теги']:
                notes_filtered[note] = notes[note]
        tegfind.setText('Сбросить поиск')
        zamlist.clear()
        teglist.clear()
        zamlist.addItems(notes_filtered)
    else:
        if tegfind.text() == 'Сбросить поиск':
            teg.clear()
            zamlist.clear()
            zamlist.addItems(notes)
            tegfind.setText('Искать заметки по тегу')

zamlist.itemClicked.connect(f_zamshow)
zamadd.clicked.connect(f_zamadd)
zamdel.clicked.connect(f_zamdel)
zamsave.clicked.connect(f_zamsave)
tegadd.clicked.connect(f_tegadd)
tegdel.clicked.connect(f_tegdel)
tegfind.clicked.connect(f_tegfind)

wind.show()
app.exec_()
