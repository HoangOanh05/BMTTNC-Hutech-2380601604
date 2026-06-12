import sys
import requests

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
# Thay đổi đường dẫn import này cho đúng với file UI Rail Fence trong dự án của bạn
from ui.railfence import Ui_MainWindow 


class RailFenceApp(QMainWindow):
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
            
            # Tính toán độ dài chuỗi thực tế sau khi loại bỏ khoảng trắng (giống logic JS)
            text_stripped = plain_text.replace(" ", "")

            # 1. Kiểm tra rỗng ô nhập khóa
            if key_raw == "":
                QMessageBox.warning(self, "Lỗi nhập liệu", "Vui lòng nhập Khóa (Key)!")
                return
            
            # 2. Kiểm tra định dạng số nguyên hợp lệ (Chặn chữ)
            try:
                key_value = int(key_raw)
            except ValueError:
                QMessageBox.warning(self, "Lỗi nhập liệu", "Khóa (Key) phải là một số nguyên hợp lệ, không được nhập chữ!")
                return

            # 3. RÀNG BUỘC LOGIC 1: Key phải >= 2
            if key_value < 2:
                QMessageBox.warning(self, "Lỗi nhập liệu", "Khóa (Key) của Rail Fence phải lớn hơn hoặc bằng 2!")
                return

            # 4. RÀNG BUỘC LOGIC 2: Key không được >= độ dài chuỗi (sau khi bỏ khoảng trắng)
            if key_value >= len(text_stripped):
                QMessageBox.warning(
                    self, 
                    "Lỗi nhập liệu", 
                    f"Khóa (Key = {key_value}) không được lớn hơn hoặc bằng độ dài chuỗi văn bản thực tế !"
                )
                return

            payload = {
                "plain_text": plain_text,
                "key": key_value
            }

            # Gửi dữ liệu lên API Flask (Cổng 8080 an toàn)
            response = requests.post(
                "http://127.0.0.1:500/api/railfence/encrypt",
                json=payload
            )

            if response.status_code == 200:
                data = response.json()
                
                if "error" in data:
                    QMessageBox.warning(self, "Lỗi Server", data["error"])
                    return

                cipher = data.get("encrypted_text") or ""
                self.ui.txt_ciphertext.setPlainText(cipher)
                QMessageBox.information(self, "Success", "Rail Fence Encrypted Successfully")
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
            
            # Tính toán độ dài chuỗi thực tế sau khi loại bỏ khoảng trắng
            text_stripped = cipher_text.replace(" ", "")

            # 1. Kiểm tra rỗng ô nhập khóa
            if key_raw == "":
                QMessageBox.warning(self, "Lỗi nhập liệu", "Vui lòng nhập Khóa (Key)!")
                return
            
            # 2. Kiểm tra định dạng số nguyên hợp lệ (Chặn chữ)
            try:
                key_value = int(key_raw)
            except ValueError:
                QMessageBox.warning(self, "Lỗi nhập liệu", "Khóa (Key) phải là một số nguyên hợp lệ!")
                return

            # 3. RÀNG BUỘC LOGIC 1: Key phải >= 2
            if key_value < 2:
                QMessageBox.warning(self, "Lỗi nhập liệu", "Khóa (Key) của Rail Fence phải lớn hơn hoặc bằng 2!")
                return

            # 4. RÀNG BUỘC LOGIC 2: Key không được >= độ dài chuỗi
            if key_value >= len(text_stripped):
                QMessageBox.warning(
                    self, 
                    "Lỗi nhập liệu", 
                    f"Khóa (Key = {key_value}) không được lớn hơn hoặc bằng độ dài chuỗi văn bản thực tế (Độ dài = {len(text_stripped)})!"
                )
                return

            payload = {
                "cipher_text": cipher_text,
                "key": key_value
            }

            # Gửi dữ liệu lên API Flask (Cổng 8080 an toàn)
            response = requests.post(
                "http://127.0.0.1:500/api/railfence/decrypt",
                json=payload
            )

            if response.status_code == 200:
                data = response.json()
                
                if "error" in data:
                    QMessageBox.warning(self, "Lỗi Server", data["error"])
                    return

                plain = data.get("decrypted_text") or ""
                self.ui.txt_plaintext.setPlainText(plain)
                QMessageBox.information(self, "Success", "Rail Fence Decrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", f"Mã lỗi {response.status_code}: {response.text}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Không thể kết nối đến Server:\n{str(e)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RailFenceApp()
    window.show()
    sys.exit(app.exec_())