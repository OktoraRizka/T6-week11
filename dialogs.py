from PySide6.QtWidgets import QDialog, QVBoxLayout, QFormLayout, QLineEdit, QTextEdit, QComboBox, QPushButton

class PostDialog(QDialog):
    def __init__(self, parent=None, data=None):
        super().__init__(parent)
        self.setWindowTitle("Form Post")
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.in_title = QLineEdit(data['title'] if data else "")
        self.in_author = QLineEdit(data['author'] if data else "")
        self.in_slug = QLineEdit(data['slug'] if data else "")
        self.in_status = QComboBox()
        self.in_status.addItems(["published", "draft"])
        if data: self.in_status.setCurrentText(data['status'])
        
        self.in_body = QTextEdit(data['body'] if data else "")

        form.addRow("Title:", self.in_title)
        form.addRow("Author:", self.in_author)
        form.addRow("Slug:", self.in_slug)
        form.addRow("Status:", self.in_status)
        form.addRow("Body:", self.in_body)
        
        layout.addLayout(form)
        
        btn_save = QPushButton("Simpan")
        btn_save.clicked.connect(self.accept)
        layout.addWidget(btn_save)

    def get_data(self):
        return {
            "title": self.in_title.text(),
            "author": self.in_author.text(),
            "slug": self.in_slug.text(),
            "status": self.in_status.currentText(),
            "body": self.in_body.toPlainText()
        }