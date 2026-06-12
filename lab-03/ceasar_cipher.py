import sys
import requests

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.caesar import Ui_MainWindow


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)

    # ================= ENCRYPT =================
    def encrypt(self):
        try:
            key_raw = self.ui.txt_key.toPlainText().strip()
            
            # 1. Kiểm tra rỗng
            if key_raw == "":
                QMessageBox.warning(self, "Lỗi nhập liệu", "Vui lòng nhập Khóa (Key)!")
                return
            
            # 2. Kiểm tra định dạng số nguyên
            try:
                key_value = int(key_raw)
            except ValueError:
                QMessageBox.warning(self, "Lỗi nhập liệu", "Khóa (Key) phải là một số nguyên hợp lệ, không được nhập chữ!")
                return

            # 3. RÀNG BUỘC CHÍNH XÁC: Chỉ cho phép số từ 1 đến 25
            if key_value < 1 or key_value > 25:
                QMessageBox.warning(self, "Lỗi nhập liệu", "Khóa (Key) của Caesar phải nằm trong khoảng từ 1 đến 25!")
                return

            payload = {
                "plain_text": self.ui.txt_plaintext.toPlainText(),
                "key": key_value
            }

            # Đổi sang port 8080 để kết nối an toàn, không bị Windows chặn
            response = requests.post(
                "http://127.0.0.1:500/api/caesar/encrypt",
                json=payload
            )

            if response.status_code == 200:
                data = response.json()
                
                if "error" in data:
                    QMessageBox.warning(self, "Lỗi Server", data["error"])
                    return

                cipher = data.get("encrypted_message") or data.get("encrypted_text") or ""
                self.ui.txt_ciphertext.setPlainText(cipher)
                QMessageBox.information(self, "Success", "Encrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", f"Mã lỗi {response.status_code}: {response.text}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Không thể kết nối đến Server:\n{str(e)}")

    # ================= DECRYPT =================
    def decrypt(self):
        try:
            key_raw = self.ui.txt_key.toPlainText().strip()
            
            if key_raw == "":
                QMessageBox.warning(self, "Lỗi nhập liệu", "Vui lòng nhập Khóa (Key)!")
                return
            
            try:
                key_value = int(key_raw)
            except ValueError:
                QMessageBox.warning(self, "Lỗi nhập liệu", "Khóa (Key) phải là một số nguyên hợp lệ!")
                return

            # 3. RÀNG BUỘC CHÍNH XÁC: Chỉ cho phép số từ 1 đến 25
            if key_value < 1 or key_value > 25:
                QMessageBox.warning(self, "Lỗi nhập liệu", "Khóa (Key) của Caesar phải nằm trong khoảng từ 1 đến 25!")
                return

            payload = {
                "cipher_text": self.ui.txt_ciphertext.toPlainText(),
                "key": key_value
            }

            # Đổi sang port 8080 để kết nối an toàn, không bị Windows chặn
            response = requests.post(
                "http://127.0.0.1:500/api/caesar/decrypt",
                json=payload
            )

            if response.status_code == 200:
                data = response.json()
                
                if "error" in data:
                    QMessageBox.warning(self, "Lỗi Server", data["error"])
                    return

                plain = data.get("decrypted_message") or data.get("decrypted_text") or ""
                self.ui.txt_plaintext.setPlainText(plain)
                QMessageBox.information(self, "Success", "Decrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", f"Mã lỗi {response.status_code}: {response.text}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Không thể kết nối đến Server:\n{str(e)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())