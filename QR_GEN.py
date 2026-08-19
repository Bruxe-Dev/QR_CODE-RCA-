import qrcode
from PIL import Image


def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def generate_qr(
    data,
    output='RCA.png',
    fill_color='#000000',
    back_color='#FFFFFF',
    logo_path=None,
    logo_size_ratio=0.25,
    version=3,
    box_size=10,
    border=4,
):
    fill = hex_to_rgb(fill_color)
    back = hex_to_rgb(back_color)

    qr = qrcode.QRCode(
        version=version,
        box_size=box_size,
        border=border,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill, back_color=back).convert('RGB')

    if logo_path:
        logo = Image.open(logo_path)

        qr_width, qr_height = img.size
        logo_max_size = int(qr_width * logo_size_ratio)
        logo.thumbnail((logo_max_size, logo_max_size), Image.LANCZOS)

        logo_w, logo_h = logo.size
        pos = ((qr_width - logo_w) // 2, (qr_height - logo_h) // 2)

        img.paste(logo, pos)

    img.save(output)
    print(f"QR Code saved to {output}")


if __name__ == '__main__':
    data = 'https://rca.ac.rw/'

    generate_qr(
        data,
        output='RCA.png',
        fill_color='#1A237E',
        back_color='#FFFFFF',
        logo_path='RCA_logo.png',
    )