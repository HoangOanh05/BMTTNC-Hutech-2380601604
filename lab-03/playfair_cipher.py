import sys
import requests

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
# Hãy đổi lại đường dẫn import này cho đúng với file UI Playfair trong dự án của bạn
from ui.playfair import Ui_MainWindow 


class PlayfairApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Kết nối sự kiện Click của nút bấm vào hàm xử lý
        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)

    # ================= ENCRYPT =================
    def encrypt(self):
        try:
            # Lấy dữ liệu văn bản gốc và khóa từ giao diện
            plain_text = self.ui.txt_plaintext.toPlainText()
            key_raw = self.ui.txt_key.toPlainText().strip()
            
            # 1. Kiểm tra rỗng ô nhập khóa
            if key_raw == "":
                QMessageBox.warning(self, "Lỗi nhập liệu", "Vui lòng nhập Khóa (Key)!")
                return
            
            # 2. RÀNG BUỘC LOGIC: Khóa chỉ được phép chứa ký tự chữ liền nhau (A-Z, a-z)
            if not key_raw.isalpha():
                QMessageBox.warning(
                    self, 
                    "Lỗi nhập liệu", 
                    "Khóa (Key) của mật mã Playfair không hợp lệ!\nChỉ chấp nhận các ký tự chữ liền nhau (A-Z, a-z), không được chứa số, khoảng trắng hay ký tự đặc biệt."
                )
                return

            payload = {
                "plain_text": plain_text,
                "key": key_raw
            }

            # Gửi dữ liệu lên API Flask (Cổng 8080)
            response = requests.post(
                "http://127.0.0.1:500/api/playfair/encrypt",
                json=payload
            )

            if response.status_code == 200:
                data = response.json()
                
                # Hiển thị lỗi từ phía Server trả về nếu có
                if "error" in data:
                    QMessageBox.warning(self, "Lỗi Server", data["error"])
                    return

                cipher = data.get("encrypted_text") or ""
                self.ui.txt_ciphertext.setPlainText(cipher)
                QMessageBox.information(self, "Success", "Playfair Encrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", f"Mã lỗi {response.status_code}: {response.text}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Không thể kết nối đến Server:\n{str(e)}")

    # ================= DECRYPT =================
    def decrypt(self):
        try:
            # Lấy dữ liệu văn bản mã hóa và khóa từ giao diện
            cipher_text = self.ui.txt_ciphertext.toPlainText()
            key_raw = self.ui.txt_key.toPlainText().strip()
            
            # 1. Kiểm tra rỗng ô nhập khóa
            if key_raw == "":
                QMessageBox.warning(self, "Lỗi nhập liệu", "Vui lòng nhập Khóa (Key)!")
                return
            
            # 2. RÀNG BUỘC LOGIC: Khóa chỉ được phép chứa ký tự chữ liền nhau (A-Z, a-z)
            if not key_raw.isalpha():
                QMessageBox.warning(
                    self, 
                    "Lỗi nhập liệu", 
                    "Khóa (Key) của mật mã Playfair không hợp lệ!\nChỉ chấp nhận các ký tự chữ liền nhau (A-Z, a-z), không được chứa số, khoảng trắng hay ký tự đặc biệt."
                )
                return

            payload = {
                "cipher_text": cipher_text,
                "key": key_raw
            }

            # Gửi dữ liệu lên API Flask (Cổng 8080)
            response = requests.post(
                "http://127.0.0.1:500/api/playfair/decrypt",
                json=payload
            )

            if response.status_code == 200:
                data = response.json()
                
                if "error" in data:
                    QMessageBox.warning(self, "Lỗi Server", data["error"])
                    return

                plain = data.get("decrypted_text") or ""
                self.ui.txt_plaintext.setPlainText(plain)
                QMessageBox.information(self, "Success", "Playfair Decrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", f"Mã lỗi {response.status_code}: {response.text}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Không thể kết nối đến Server:\n{str(e)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PlayfairApp()
    window.show()
    sys.exit(app.exec_())