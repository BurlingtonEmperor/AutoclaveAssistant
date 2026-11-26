from flask import Flask, render_template, request, jsonify;
from flask_socketio import SocketIO, emit;

import subprocess
import sys

import json
import re

from PyQt6.QtCore import QUrl, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWebEngineCore import QWebEngineProfile
from PyQt6.QtWebEngineWidgets import QWebEngineView

from threading import Timer;

class MiniBrowser(QMainWindow):
  def __init__(self, url):
    super().__init__()
        
    self.setWindowTitle("Autoclave Assistant")
    self.resize(1280, 720)  
        
    self.browser = QWebEngineView()
    self.browser.setUrl(QUrl(url))
        
    self.browser.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)
        
    self.setCentralWidget(self.browser)

URL = "http://127.0.0.1:5005"
app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
  return render_template("index.html")

def begin_window():
  l_app = QApplication(sys.argv)

  window = MiniBrowser(URL)
  window.show()

  sys.exit(l_app.exec())

if __name__ == '__main__':
  Timer(1, begin_window).start()
  socketio.run(app, port=5005, debug=True, use_reloader=False)