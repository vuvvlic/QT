import csv
import os
import sqlite3
import sys
from random import choice, shuffle, sample

from PyQt5 import uic
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QPixmap, QColor
from PyQt5.QtWidgets import QMainWindow, QApplication, QMessageBox
from PyQt5.QtWidgets import QTableWidgetItem


class Okno1(QMainWindow):  # открывается начальное окно
    def __init__(self):
        super().__init__()
        uic.loadUi('ege.ui', self)

        self.button.clicked.connect(self.run)
        self.marathon.clicked.connect(self.run_2)
        self.my.clicked.connect(self.run_3)

    def run_3(self):  # для открытия "Сгенерировть свой вариант"
        self.okno4 = MyVarint()
        self.okno4.show()

    def run(self):  # для открытия "Сгенерировть вариант"
        self.okno2 = GenVarint()
        self.okno2.show()

    def run_2(self):  # для открытия "Марафон"
        self.okno3 = Marathon()
        self.okno3.show()


class GenVarint(QMainWindow):  # "Сгенерировть вариант"
    def __init__(self):
        super().__init__()
        uic.loadUi('variant.ui', self)
        self.file_s = [3, 9, 10, 22, 17, 18, 24]
        self.p_otvet = []

        with open('check.csv', 'w', encoding='utf-8') as file:
            s = file.write('')
        if s:
            os.remove('check.csv')

        self.count = 1
        self.p_otvet.append('Ваш ответ;правильный ответ;первичный балл')
        con = sqlite3.connect('baza_EGE')
        iff = """SELECT * FROM tasks
        WHERE zadanie == '1'"""
        cur = con.cursor()
        result = list(cur.execute(iff).fetchall())
        con.close()
        self.s = choice(result)
        image__ = f'task_fail/{self.s[3]}'
        self.pixmap = QPixmap(image__)
        self.image.setPixmap(self.pixmap)

        self.nextt.clicked.connect(self.changing_tasks)

        self.timer__ = QTimer(self)
        self.timer__.start(1000)
        self.step = 14400
        self.number.setText('Задание 1/27')
        self.timer__.timeout.connect(self.display_time)

        self.complete.clicked.connect(self.finish_the_job)

    def finish_the_job(self):    # окончание работы
        valid = QMessageBox.question(self, '', "Действительно хотите завершить работу",
                                     QMessageBox.Yes, QMessageBox.No)
        if valid == QMessageBox.Yes:
            d = self.otvet.text()

            if self.count == 1:
                if d == self.s[2] and d:
                    self.p_otvet.append(f'{d};{self.s[2]};1')
                else:
                    self.p_otvet.append(f'{d};{self.s[2]};0')
            elif self.count == 27 or self.count == 26:
                d__ = d.split()
                ss = self.s[2].split()
                if not d__:
                    d__ = ['', '']
                elif len(d__) == 1:
                    d__ += ['']
                if d__[0] == ss[0] and d__[1] == ss[1]:
                    self.p_otvet.append(f'{d};{self.s[2]};2')
                elif d__[0] != ss[0] and d__[1] == ss[1]:
                    self.p_otvet.append(f'{d};{self.s[2]};1')
                elif d__[0] == ss[0] and d__[1] != ss[1]:
                    self.p_otvet.append(f'{d};{self.s[2]};1')
                else:
                    self.p_otvet.append(f'{d};{self.s[2]};0')
            else:
                if d == self.s[2] and self.count != 27 and d:
                    self.p_otvet.append(f'{d};{self.s[2]};1')
                else:
                    if self.count != 27:
                        self.p_otvet.append(f'{d};{self.s[2]};0')
            with open('check.csv', 'w', encoding='utf-8') as file2:
                while len(self.p_otvet) != 27:
                    self.p_otvet.append(';;0')

                r = '\n'.join(self.p_otvet)
                file2.write(r)
            self.hide()
            self.itog_okno = LastWindow()
            self.itog_okno.show()

    def display_time(self):    # таймер
        self.step -= 1
        self.timee.setText(str(self.step))
        if self.step == 0:
            self.timer__.stop()

            valid = QMessageBox.question(self, '', "Закончилось время",
                                         QMessageBox.Yes)
            if valid == QMessageBox.Yes:
                d = self.otvet.text()

                if self.count == 1:
                    if d == self.s[2] and d:
                        self.p_otvet.append(f'{d};{self.s[2]};1')
                    else:
                        self.p_otvet.append(f'{d};{self.s[2]};0')
                elif self.count == 27 or self.count == 26:
                    d__ = d.split()
                    ss = self.s[2].split()
                    if not d__:
                        d__ = ['', '']
                    elif len(d__) == 1:
                        d__ += ['']
                    if d__[0] == ss[0] and d__[1] == ss[1]:
                        self.p_otvet.append(f'{d};{self.s[2]};2')
                    elif d__[0] != ss[0] and d__[1] == ss[1]:
                        self.p_otvet.append(f'{d};{self.s[2]};1')
                    elif d__[0] == ss[0] and d__[1] != ss[1]:
                        self.p_otvet.append(f'{d};{self.s[2]};1')
                    else:
                        self.p_otvet.append(f'{d};{self.s[2]};0')
                else:
                    if d == self.s[2] and self.count != 27 and d:
                        self.p_otvet.append(f'{d};{self.s[2]};1')
                    else:
                        if self.count != 27:
                            self.p_otvet.append(f'{d};{self.s[2]};0')
                with open('check.csv', 'w', encoding='utf-8') as file2:
                    while len(self.p_otvet) != 27:
                        self.p_otvet.append(';;0')

                    r = '\n'.join(self.p_otvet)
                    file2.write(r)
                self.hide()
                self.itog_okno = LastWindow()
                self.itog_okno.show()

    def changing_tasks(self):   # проверка по заданиям и занесение в csv
        self.count += 1
        self.number.setText(f'Задание {self.count}/27')
        d = self.otvet.text()
        self.otvet.setText('')
        if d == self.s[2] and self.count != 27 and d:
            self.p_otvet.append(f'{d};{self.s[2]};1')
        else:
            if self.count != 27:
                self.p_otvet.append(f'{d};{self.s[2]};0')

        if self.count == 27:
            d__ = d.split()
            ss = self.s[2].split()

            if not d__:
                d__ = ['', '']
            elif len(d__) == 1:
                d__ += ['']

            if d__[0] == ss[0] and d__[1] == ss[1]:
                self.p_otvet.append(f'{d};{self.s[2]};2')
            elif d__[0] != ss[0] and d__[1] == ss[1]:
                self.p_otvet.append(f'{d};{self.s[2]};1')
            elif d__[0] == ss[0] and d__[1] != ss[1]:
                self.p_otvet.append(f'{d};{self.s[2]};1')
            else:
                self.p_otvet.append(f'{d};{self.s[2]};0')

        con = sqlite3.connect('baza_EGE')
        iff = f"""SELECT * FROM tasks
                        WHERE zadanie == '{self.count}'"""
        cur = con.cursor()
        result = list(cur.execute(iff).fetchall())
        con.close()
        self.s = choice(result)
        image__ = f'task_fail/{self.s[3]}'
        self.pixmap = QPixmap(image__)
        self.image.setPixmap(self.pixmap)
        if self.count in self.file_s:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files
                    WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            result__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            self.silka.setText(f'<a href="{result__[1]}">Открыть файл</a>')
            self.silka.setOpenExternalLinks(True)
        elif self.count == 26:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files
                                WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            result__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            self.silka.setText(f'<a href="{result__[1]}">Открыть файл</a>')
            self.silka.setOpenExternalLinks(True)
        elif self.count == 27:
            self.nextt.hide()
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files
                                WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            result__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            ssss = result__[1].split()
            self.silka.setText(f'<a href="{ssss[0]}">Открыть файл A</a>')
            self.silka_2.setText(f'<a href="{ssss[1]}">Открыть файл B</a>')
            self.silka.setOpenExternalLinks(True)
            self.silka_2.setOpenExternalLinks(True)
        else:
            self.silka.setText('')
            self.silka.setOpenExternalLinks(False)


class LastWindow(QMainWindow):  # Результат после варанта
    def __init__(self):
        super().__init__()
        uic.loadUi('itog.ui', self)
        bal = {'1': 7, '2': 14, '3': 20, '4': 27, '5': 34, '6': 40, '7': 43, '8': 46, '9': 48, '10': 51, '11': 54,
               '12': 56, '13': 59, '14': 62, '15': 64, '16': 67, '17': 70, '18': 72, '19': 75, '20': 78, '21': 80,
               '22': 83, '23': 85, '24': 88, '25': 90, '26': 93, '27': 95, '28': 98, '29': 100, '0': 0}

        with open('check.csv', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile, delimiter=';', quotechar='"')
            title = next(reader)
            self.table_answer.setColumnCount(len(title))
            self.table_answer.setHorizontalHeaderLabels(title)
            self.table_answer.setRowCount(0)
            for i, row in enumerate(reader):
                self.table_answer.setRowCount(
                    self.table_answer.rowCount() + 1)
                for j, elem in enumerate(row):
                    self.table_answer.setItem(
                        i, j, QTableWidgetItem(elem))
        self.table_answer.resizeColumnsToContents()

        count = 0
        with open('check.csv', encoding='utf-8') as csvfile:
            reader = list(csv.reader(csvfile, delimiter=';'))
            del reader[0]
            for i in range(len(reader)):
                if i == 26 or i == 25:
                    if reader[i][-1] == '0':
                        self.color_row(i, QColor(255, 43, 43))
                    elif reader[i][-1] == '1':
                        self.color_row(i, QColor(255, 255, 1))
                        count += 1
                    elif reader[i][-1] == '2':
                        self.color_row(i, QColor(80, 200, 120))
                        count += 2
                else:
                    if reader[i][-1] == '0':
                        self.color_row(i, QColor(255, 43, 43))
                    elif reader[i][-1] == '1':
                        self.color_row(i, QColor(80, 200, 120))
                        count += 1

        self.ball_pervich.setText(f'Вы набрали {str(count)} первичных баллов')
        d = bal[str(count)]
        self.ball_vtorich.setText(f'Вы набрали {d} вторичных баллов')

    def color_row(self, row, color):  # добавляет цвет в ряд
        for i in range(self.table_answer.columnCount()):
            self.table_answer.item(row, i).setBackground(color)


class Marathon(QMainWindow):  # марафон
    def __init__(self):
        super().__init__()
        uic.loadUi('marathon.ui', self)
        self.file_s = [3, 9, 10, 22, 17, 18, 24, 26]

        self.true_answer = 0
        self.count = 0
        iff = """SELECT * FROM tasks
        WHERE id < 300"""
        con = sqlite3.connect('baza_EGE')
        cur = con.cursor()
        self.result = list(cur.execute(iff).fetchall())
        con.close()
        shuffle(self.result)
        self.s = self.result[self.count]
        image = f'task_fail/{self.s[3]}'
        self.imagee = QPixmap(image)
        self.pix_image.setPixmap(self.imagee)
        self.number.setText('Задание 1/133')
        if int(self.s[1]) in self.file_s:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files 
            WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            res__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            self.file_1.setText(f'<a href="{res__[1]}">Открыть файл</a>')
            self.file_1.setOpenExternalLinks(True)
        elif int(self.s[1]) == 27:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files 
                        WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            res__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            ssss = res__[1].split()
            self.file_1.setText(f'<a href="{ssss[0]}">Открыть файл A</a>')
            self.file_2.setText(f'<a href="{ssss[1]}">Открыть файл B</a>')
            self.file_2.setOpenExternalLinks(True)
            self.file_1.setOpenExternalLinks(True)
        else:
            self.file_1.setText('')
            self.file_2.setText('')
            self.file_2.setOpenExternalLinks(False)
            self.file_1.setOpenExternalLinks(False)

        self.otvet_button.clicked.connect(self.changing_tasks)
        self.sdat_rab.clicked.connect(self.finish_the_job)

    def changing_tasks(self): # проверка по заданиям
        self.count += 1
        d = self.otvet_line.text()
        self.otvet_line.setText('')

        if d == self.s[2]:
            valid = QMessageBox.question(self, '', "Правильно",
                                         QMessageBox.Yes)
            self.true_answer += 1
        else:
            valid = QMessageBox.question(self, '', f"НЕ правильно Ответ:{self.s[2]}",
                                         QMessageBox.Yes)

        self.s = self.result[self.count]

        image = f'task_fail/{self.s[3]}'
        self.imagee = QPixmap(image)
        self.pix_image.setPixmap(self.imagee)
        self.number.setText(f'Задание {self.count + 1}/133')

        if int(self.s[1]) in self.file_s:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files 
            WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            res__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            self.file_1.setText(f'<a href="{res__[1]}">Открыть файл</a>')
            self.file_1.setOpenExternalLinks(True)
        elif int(self.s[1]) == 27:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files 
                        WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            res__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            ssss = res__[1].split()
            self.file_1.setText(f'<a href="{ssss[0]}">Открыть файл A</a>')
            self.file_2.setText(f'<a href="{ssss[1]}">Открыть файл B</a>')
            self.file_2.setOpenExternalLinks(True)
            self.file_1.setOpenExternalLinks(True)
        else:
            self.file_1.setText('')
            self.file_2.setText('')
            self.file_2.setOpenExternalLinks(False)
            self.file_1.setOpenExternalLinks(False)

        if self.count + 1 == 133:
            self.otvet_button.hide()

    def finish_the_job(self): # окончании работы
        valid = QMessageBox.question(self, '', "Действительно хотите завершить работу",
                                     QMessageBox.Yes, QMessageBox.No)
        if valid == QMessageBox.Yes:
            self.hide()
            v = QMessageBox.question(self, '', f"Правильных ответов: {self.true_answer}",
                                     QMessageBox.Yes)


class MyVarint(QMainWindow): # сгенерировать свой вариант
    def __init__(self):
        super().__init__()
        uic.loadUi('my.ui', self)

        self.pusk.clicked.connect(self.rum_m)

    def rum_m(self):   # настраивание кол-во задание по темам
        d1 = self.num_1.text()
        d2 = self.num_2.text()
        d3 = self.num_3.text()
        d4 = self.num_4.text()
        d5 = self.num_5.text()
        d6 = self.num_6.text()
        d7 = self.num_7.text()
        d8 = self.num_8.text()
        d9 = self.num_9.text()
        d10 = self.num_10.text()
        d11 = self.num_11.text()
        d12 = self.num_12.text()
        d13 = self.num_13.text()
        d14 = self.num_14.text()
        d15 = self.num_15.text()
        d16 = self.num_16.text()
        d17 = self.num_17.text()
        d18 = self.num_18.text()
        d19 = self.num_19.text()
        d20 = self.num_20.text()
        d21 = self.num_21.text()
        d22 = self.num_22.text()
        d23 = self.num_23.text()
        d24 = self.num_24.text()
        d25 = self.num_25.text()
        d26 = self.num_26.text()
        d27 = self.num_27.text()
        p = [str(d1), str(d2), str(d3), str(d4), str(d5), str(d6), str(d7), str(d8), str(d9), str(d10), str(d11),
             str(d12), str(d13), str(d14), str(d15), str(d16), str(d17), str(d18), str(d19), str(d20), str(d21),
             str(d22), str(d23), str(d24), str(d25), str(d26), str(d27)]
        rr = p.count('0')
        if rr == 27:
            valid = QMessageBox.question(self, '', "Выберете хотя бы одно задание",
                                         QMessageBox.Ok)
        else:
            c = '\n'.join(p)
            with open('var.txt', 'w', encoding='utf-8') as file:
                file.write(c)
            self.hide()
            self.mm = MyVarint2()
            self.mm.show()


class MyVarint2(QMainWindow): # едет генерация варианта
    def __init__(self):
        super().__init__()
        uic.loadUi('my2.ui', self)
        self.file_s = [3, 9, 10, 22, 17, 18, 24, 26]
        self.zadania = []
        self.count = 0
        self.true_answer = 0
        self.vsego = 0

        with open('var.txt', encoding='utf-8') as file:
            fil = file.read().split('\n')
            s = 0
            for i in fil:
                s += 1
                if int(i) > 0 and s != 28:
                    con = sqlite3.connect('baza_EGE')
                    iff = f"""SELECT * FROM tasks
                    WHERE zadanie == '{s}'"""
                    cur = con.cursor()
                    resc = list(cur.execute(iff).fetchall())
                    con.close()
                    r = sample(resc, k=int(i))
                    self.zadania += r
                    self.vsego += int(i)

        self.s = self.zadania[self.count]
        image = f'task_fail/{self.s[3]}'
        self.dd = QPixmap(image)
        self.image_pix.setPixmap(self.dd)
        self.number.setText(f"Задание {1}/{self.vsego}")

        if int(self.s[1]) in self.file_s:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files 
            WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            res__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            self.file_1.setText(f'<a href="{res__[1]}">Открыть файл</a>')
            self.file_1.setOpenExternalLinks(True)
        elif int(self.s[1]) == 27:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files 
                        WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            res__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            ssss = res__[1].split()
            self.file_1.setText(f'<a href="{ssss[0]}">Открыть файл A</a>')
            self.file_2.setText(f'<a href="{ssss[1]}">Открыть файл B</a>')
            self.file_2.setOpenExternalLinks(True)
            self.file_1.setOpenExternalLinks(True)
        else:
            self.file_1.setText('')
            self.file_2.setText('')
            self.file_2.setOpenExternalLinks(False)
            self.file_1.setOpenExternalLinks(False)
        if self.count + 1 == self.vsego:
            self.nextt.hide()

        self.nextt.clicked.connect(self.changing_tasks)
        self.zaver.clicked.connect(self.finish_the_job)

    def finish_the_job(self): # окончании работы
        valid = QMessageBox.question(self, '', "Действительно хотите завершить работу",
                                     QMessageBox.Yes, QMessageBox.No)
        if valid == QMessageBox.Yes:
            self.hide()
            v = QMessageBox.question(self, '', f"Правильных ответов: {self.true_answer}",
                                     QMessageBox.Yes)

    def changing_tasks(self):    # проверка по заданиям
        self.count += 1
        d = self.otvet.text()
        if self.count + 1 == self.vsego:
            self.nextt.hide()

        self.otvet.setText('')
        if d == self.s[2]:
            valid = QMessageBox.question(self, '', "Правильно",
                                         QMessageBox.Yes)
            self.true_answer += 1
        else:
            valid = QMessageBox.question(self, '', f"НЕ правильно Ответ:{self.s[2]}",
                                         QMessageBox.Yes)
        self.s = self.zadania[self.count]

        image = f'task_fail/{self.s[3]}'
        self.imagee = QPixmap(image)
        self.image_pix.setPixmap(self.imagee)
        self.number.setText(f"Задание {self.count + 1}/{self.vsego}")

        if int(self.s[1]) in self.file_s:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files 
            WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            res__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            self.file_1.setText(f'<a href="{res__[1]}">Открыть файл</a>')
            self.file_1.setOpenExternalLinks(True)
        elif int(self.s[1]) == 27:
            con__ = sqlite3.connect('baza_EGE')
            iff__ = f"""SELECT * FROM open_files 
                        WHERE id == {self.s[0]}"""
            cur__ = con__.cursor()
            res__ = list(cur__.execute(iff__).fetchall())[0]
            con__.close()
            ssss = res__[1].split()
            self.file_1.setText(f'<a href="{ssss[0]}">Открыть файл A</a>')
            self.file_2.setText(f'<a href="{ssss[1]}">Открыть файл B</a>')
            self.file_2.setOpenExternalLinks(True)
            self.file_1.setOpenExternalLinks(True)
        else:
            self.file_1.setText('')
            self.file_2.setText('')
            self.file_2.setOpenExternalLinks(False)
            self.file_1.setOpenExternalLinks(False)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Okno1()
    ex.show()
    sys.exit(app.exec_())
