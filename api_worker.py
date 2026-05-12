from PySide6.QtCore import QObject, Signal
from api_service import ApiService

class ApiWorker(QObject):
    finished = Signal()
    success = Signal(object)
    error = Signal(str)
    validation_error = Signal(str) 

    def __init__(self, action, post_id=None, data=None):
        super().__init__()
        self.action = action
        self.post_id = post_id
        self.data = data
        self.service = ApiService()

    def run(self):
        try:
            if self.action == "get_all":
                result = self.service.get_posts()
                self.success.emit(result)
            
            elif self.action == "create":
                resp = self.service.create_post(self.data)
                if resp.status_code == 422:
                    self.validation_error.emit("Slug sudah digunakan, gunakan slug unik!")
                else:
                    resp.raise_for_status()
                    self.success.emit(resp.json())

            elif self.action == "update":
                result = self.service.update_post(self.post_id, self.data)
                self.success.emit(result)

            elif self.action == "delete":
                self.service.delete_post(self.post_id)
                self.success.emit(True)

        except Exception as e:
            self.error.emit(str(e))
        finally:
            self.finished.emit()