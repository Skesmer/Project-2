from PyQt6.QtWidgets import *
from gui import *

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.input_calandar.setFocus()
        self.button_submit.clicked.connect(self.submit_values)

    def submit_values(self):
        date = self.input_calandar.date().toString('yyyy-MM-dd')
        alkalinity = self.input_alkalinity.toPlainText()
        calcium = self.input_calcium.toPlainText()
        magnesium = self.input_magnesium.toPlainText()
        salinity = self.input_salinity.toPlainText()
        nitrate = self.input_nitrate.toPlainText()
        phosphate = self.input_phosphate.toPlainText()

        if not alkalinity or not calcium or not magnesium or not salinity or not nitrate or not phosphate:
            self.statusbar.showMessage('All fields required')
            return

        try:
            alkalinity = float(alkalinity)
            calcium = float(calcium)
            magnesium = float(magnesium)
            salinity = float(salinity)
            nitrate = float(nitrate)
            phosphate = float(phosphate)
        except:
            self.statusbar.showMessage('Invalid input')
            return

        message = self.check_parameters(alkalinity, calcium, magnesium, salinity, nitrate, phosphate)

        file = open('parameters.csv', 'a')
        file.write(date + ',' + str(alkalinity) + ',' + str(calcium) + ',' + str(magnesium) + ',' + str(salinity) + ',' + str(nitrate) + ',' + str(phosphate) + '\n')
        file.close()

        self.statusbar.showMessage(message)

    def check_parameters(self, alkalinity, calcium, magnesium, salinity, nitrate, phosphate):
        message = ''

        if alkalinity < 6 or alkalinity > 14:
            message = message + 'Emergency Alkalinity\n'
        elif alkalinity < 8:
            message = message + 'Increase Alkalinity\n'
        elif alkalinity > 12:
            message = message + 'Decrease Alkalinity\n'

        if calcium < 350 or calcium > 500:
            message = message + 'Emergency Calcium\n'
        elif calcium < 400:
            message = message + 'Increase Calcium\n'
        elif calcium > 450:
            message = message + 'Decrease Calcium\n'

        if magnesium < 1100 or magnesium > 1600:
            message = message + 'Emergency Magnesium\n'
        elif magnesium < 1250:
            message = message + 'Increase Magnesium\n'
        elif magnesium > 1400:
            message = message + 'Decrease Magnesium\n'

        if salinity < 1.020 or salinity > 1.030:
            message = message + 'Emergency Salinity\n'
        elif salinity < 1.025:
            message = message + 'Increase Salinity\n'
        elif salinity > 1.026:
            message = message + 'Decrease Salinity\n'

        if nitrate > 40:
            message = message + 'Emergency Nitrate\n'
        elif nitrate > 15:
            message = message + 'Decrease Nitrate\n'

        if phosphate > 0.5:
            message = message + 'Emergency Phosphate\n'
        elif phosphate > 0.1:
            message = message + 'Decrease Phosphate\n'

        if message == '':
            message = 'All Good'

        return message
