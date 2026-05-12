# Nama : Oktora Rizka Arifin
# NIM : F1D02410145
# KELAS : C


import os
import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QLabel, QMessageBox, QSplitter, QTextEdit)
from PySide6.QtCore import QThread, Qt
from api_worker import ApiWorker
from dialogs import PostDialog

class PostManagerApp(QMainWindow):
    def apply_stylesheet(self):
        file_path = os.path.join(os.path.dirname(__file__), "style.qss")
        if os.path.exists(file_path):
            with open(file_path, "r") as f:
                self.setStyleSheet(f.read())
        
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Post Manager Desktop")
        self.resize(1000, 600)
        self.posts_data = []
        self.setup_ui()
        self.apply_stylesheet() 
        self.fetch_posts()
    

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setSpacing(10)
        layout.setContentsMargins(12, 12, 12, 12)

        # === STATUS LABEL (Kecil & Compact) ===
        self.status_label = QLabel(" ✅ SYSTEM READY ")
        self.status_label.setFixedHeight(32)          # Batasi tinggi
        self.status_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        layout.addWidget(self.status_label)

        # Tombol Aksi
        btn_layout = QHBoxLayout()
        self.btn_add = QPushButton("➕ Tambah Post")
        self.btn_edit = QPushButton("✏️ Edit Post")
        self.btn_del = QPushButton("🗑️ Hapus Post")
        
        self.btn_add.setObjectName("btn_add")
        
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_edit)
        btn_layout.addWidget(self.btn_del)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        # Splitter (Table + Detail)
        splitter = QSplitter(Qt.Horizontal)
        splitter.setHandleWidth(6)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["ID", "Judul", "Author", "Status"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setAlternatingRowColors(True)

        self.detail_view = QTextEdit()
        self.detail_view.setReadOnly(True)
        self.detail_view.setObjectName("detail_view")
        self.detail_view.setPlaceholderText("Pilih sebuah post untuk melihat detail...")

        splitter.addWidget(self.table)
        splitter.addWidget(self.detail_view)
        splitter.setStretchFactor(0, 3)
        splitter.setStretchFactor(1, 2)

        layout.addWidget(splitter)

        # Signals
        self.btn_add.clicked.connect(self.add_post)
        self.btn_edit.clicked.connect(self.edit_post)
        self.btn_del.clicked.connect(self.delete_post)
        self.table.itemSelectionChanged.connect(self.on_selection_changed)

    def run_worker(self, action, post_id=None, data=None, success_callback=None):
        self.set_loading(True)
        self.thread = QThread()
        self.worker = ApiWorker(action, post_id, data)
        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)
        self.worker.success.connect(success_callback)
        self.worker.error.connect(self.on_error)
        self.worker.validation_error.connect(lambda m: QMessageBox.warning(self, "Validasi", m))
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(lambda: self.set_loading(False))
        self.thread.start()

    def set_loading(self, loading):
        if loading:
            self.status_label.setText(" ⏳ LOADING... PLEASE WAIT ")
            self.status_label.setStyleSheet("""
                background-color: #F1C40F; 
                color: #2C3E50; 
                border-radius: 6px;
                font-weight: bold;
                padding: 6px 12px;
            """)
            self.btn_add.setEnabled(False)
            self.btn_edit.setEnabled(False)
            self.btn_del.setEnabled(False)
        else:
            self.status_label.setText(" ✅ SYSTEM READY ")
            self.status_label.setStyleSheet("""
                background-color: #27AE60; 
                color: white; 
                border-radius: 6px;
                font-weight: bold;
                padding: 6px 12px;
            """)
            self.btn_add.setEnabled(True)
            
    def fetch_posts(self):
        self.run_worker("get_all", success_callback=self.refresh_table)

    def refresh_table(self, data):
        self.posts_data = data
        self.table.setRowCount(0)
        for p in data:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(str(p['id'])))
            self.table.setItem(row, 1, QTableWidgetItem(p['title']))
            self.table.setItem(row, 2, QTableWidgetItem(p['author']))
            self.table.setItem(row, 3, QTableWidgetItem(p['status']))

    def on_selection_changed(self):
        row = self.table.currentRow()
        
        if row < 0 or row >= len(self.posts_data):
            self.btn_edit.setEnabled(False)
            self.btn_del.setEnabled(False)
            self.detail_view.clear() 
            return

        self.btn_edit.setEnabled(True)
        self.btn_del.setEnabled(True)
        
        p = self.posts_data[row]
        self.detail_view.setHtml(
            f"<h3>{p['title']}</h3>"
            f"<p><b>Author:</b> {p['author']}</p>"
            f"<hr>"
            f"<p>{p['body']}</p>"
        )

    def add_post(self):
        dlg = PostDialog(self)
        if dlg.exec():
            self.run_worker("create", data=dlg.get_data(), success_callback=lambda x: self.fetch_posts())

    def edit_post(self):
        row = self.table.currentRow()
        p = self.posts_data[row]
        dlg = PostDialog(self, p)
        if dlg.exec():
            self.run_worker("update", post_id=p['id'], data=dlg.get_data(), success_callback=lambda x: self.fetch_posts())

    def delete_post(self):
        row = self.table.currentRow()
        p = self.posts_data[row]
        ans = QMessageBox.question(self, "Hapus", f"Hapus post {p['id']}?")
        if ans == QMessageBox.Yes:
            self.run_worker("delete", post_id=p['id'], success_callback=lambda x: self.fetch_posts())
        

    def on_error(self, msg):
        self.status_label.setText(f" ❌ ERROR: {msg[:30]}... ")
        self.status_label.setStyleSheet("""
            background-color: #E74C3C; 
            color: white; 
            border-radius: 4px;
        """)
        QMessageBox.critical(self, "System Error", msg)
            
    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PostManagerApp()
    window.show()
    sys.exit(app.exec())