import sys
import ctypes
from PyQt5 import QtWidgets
from PyQt5.Qt import QIcon
from ui.main_window import YXWindow

try:
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("myappid")
except AttributeError:
    pass

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    app.setWindowIcon(QIcon(":/yx/source/yxlogo.jpg"))
    ui = YXWindow()
    ui.show()
    sys.exit(app.exec_())
