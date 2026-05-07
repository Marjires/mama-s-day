import qrcode
from PIL import Image

# YOUR GITHUB PAGE LINK
my_link = "https://marjires.github.io/mama-s-day/"

# CREATE QR
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=12,
    border=4
)

qr.add_data(my_link)
qr.make(fit=True)

# QR IMAGE
qr_img = qr.make_image(
    fill_color="#ff4f8b",
    back_color="white"
).convert('RGB')

# OPTIONAL: ADD SMALL HEART LOGO IN CENTER
try:
    logo = Image.open("heart.png")

    # Resize logo
    size = 80
    logo = logo.resize((size, size))

    # Position center
    pos = (
        (qr_img.size[0] - size) // 2,
        (qr_img.size[1] - size) // 2
    )

    qr_img.paste(logo, pos, mask=logo)

except:
    print("No heart.png found, creating QR without logo.")

# SAVE QR
qr_img.save("mothers_day_qr.png")

print("💖 Mother's Day QR Created Successfully!")