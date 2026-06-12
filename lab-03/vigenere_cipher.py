import sys
import requests

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
# Nhớ import đúng file giao diện UI của Vigenere trong thư mục ui của bạn
from ui.vigenere import Ui_MainWindow 


class VigenereApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Kết nối sự kiện Click của nút bấm tới hàm xử lý
        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)

    # ================= ENCRYPT =================
    def encrypt(self):
        try:
            # Lấy chuỗi từ ô nhập Key và xóa khoảng trắng thừa
            key_raw = self.ui.txt_key.toPlainText().strip()
            
            # ĐIỀU KIỆN 1: Kiểm tra rỗng
            if key_raw == "":
                QMessageBox.warning(self, "Lỗi nhập liệu", "Vui lòng nhập Khóa (Key)!")
                return
            
            # ĐIỀU KIỆN 2: RÀNG BUỘC FRONTEND - Chặn gõ số, khoảng trắng, ký tự đặc biệt
            if not key_raw.isalpha():
                QMessageBox.warning(
                    self, 
                    "Lỗi nhập liệu", 
                    "Khóa (Key) của mật mã Vigenere chỉ được phép chứa ký tự chữ (A-Z hoặc a-z)!\nKhông được chứa số hoặc ký tự đặc biệt."
                )
                return

            payload = {
                "plain_text": self.ui.txt_plaintext.toPlainText(),
                "key": key_raw
            }

            # Gửi request lên cổng 8080 (Khớp với cấu hình Backend)
            response = requests.post(
                "http://127.0.0.1:500/api/vigenere/encrypt",
                json=payload
            )

            if response.status_code == 200:
                data = response.json()
                
                # Hiển thị lỗi tùy biến nếu Backend trả về dạng JSON error
                if "error" in data:
                    QMessageBox.warning(self, "Lỗi Server", data["error"])
                    return

                cipher = data.get("encrypted_text") or ""
                self.ui.txt_ciphertext.setPlainText(cipher)
                QMessageBox.information(self, "Success", "Vigenere Encrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", f"Mã lỗi {response.status_code}: {response.text}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Không thể kết nối đến Server:\n{str(e)}")

    # ================= DECRYPT =================
    def decrypt(self):
        try:
            key_raw = self.ui.txt_key.toPlainText().strip()
            
            # ĐIỀU KIỆN 1: Kiểm tra rỗng
            if key_raw == "":
                QMessageBox.warning(self, "Lỗi nhập liệu", "Vui lòng nhập Khóa (Key)!")
                return
            
            # ĐIỀU KIỆN 2: RÀNG BUỘC FRONTEND - Chặn gõ số, khoảng trắng, ký tự đặc biệt
            if not key_raw.isalpha():
                QMessageBox.warning(
                    self, 
                    "Lỗi nhập liệu", 
                    "Khóa (Key) của mật mã Vigenere chỉ được phép chứa ký tự chữ (A-Z hoặc a-z)!\nKhông được chứa số hoặc ký tự đặc biệt."
                )
                return

            payload = {
                "cipher_text": self.ui.txt_ciphertext.toPlainText(),
                "key": key_raw
            }

            response = requests.post(
                "http://127.0.0.1:500/api/vigenere/decrypt",
                json=payload
            )

            if response.status_code == 200:
                data = response.json()
                
                if "error" in data:
                    QMessageBox.warning(self, "Lỗi Server", data["error"])
                    return

                plain = data.get("decrypted_text") or ""
                self.ui.txt_plaintext.setPlainText(plain)
                QMessageBox.information(self, "Success", "Vigenere Decrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", f"Mã lỗi {response.status_code}: {response.text}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Không thể kết nối đến Server:\n{str(e)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VigenereApp()
    window.show()
    sys.exit(app.exec_())