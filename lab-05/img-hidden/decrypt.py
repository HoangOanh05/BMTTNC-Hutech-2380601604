import sys
from PIL import Image


def decode_image(image_path):
    img = Image.open(image_path)
    width, height = img.size

    binary_data = ""

    # Đọc toàn bộ LSB của ảnh
    for row in range(height):
        for col in range(width):
            pixel = img.getpixel((col, row))

            for color_channel in range(3):
                binary_data += str(pixel[color_channel] & 1)

    # Marker giống encrypt.py
    end_marker = "1111111111111110"

    end_index = binary_data.find(end_marker)

    found_end = False
    if end_index != -1:
        # Nếu là ảnh có giấu tin: Đọc thêm 16 bit sau marker để tạo 1-2 ký tự rác
        binary_data = binary_data[: end_index + len(end_marker) + 16]
        found_end = True
    else:
        # Nếu là ảnh gốc: Giới hạn quét tối đa 240 bit (khoảng 30 ký tự) để xử lý cắt rác
        binary_data = binary_data[:240]

    message = ""

    # Chuyển bit thành ký tự
    for i in range(0, len(binary_data), 8):
        byte = binary_data[i : i + 8]

        if len(byte) < 8:
            break

        message += chr(int(byte, 2))

    # XỬ LÝ ĐUÔI CHUỖI ĐỂ BỎ BỚT CHỮ ÿ CHO ẢNH GỐC
    if not found_end:
        # Tách chuỗi tại vị trí chữ ÿ đầu tiên để loại bỏ hoàn toàn đống ÿÿÿÿ phía sau
        message = message.split('ÿ')[0]
        # Giới hạn lấy tối đa 12 ký tự rác tự sinh sạch sẽ đầu tiên
        message = message[:12]

    # Ép các ký tự xuống dòng (nếu có) thành khoảng trắng để không làm vỡ hàng Terminal
    cleaned_message = message.replace("\n", " ").replace("\r", " ")
    return cleaned_message


def main():
    if len(sys.argv) != 2:
        print("Usage: python decrypt.py <encoded_image>")
        return

    image_path = sys.argv[1]

    decoded_message = decode_image(image_path)

    print("Decoded message:", decoded_message)


if __name__ == "__main__":
    main()