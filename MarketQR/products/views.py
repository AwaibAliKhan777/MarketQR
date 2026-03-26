from django.shortcuts import render, get_object_or_404
from .models import Product
import qrcode
from io import BytesIO
import base64

def product_qr(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=5
    )
    qr.add_data(f'Product: {product.name}, Price: {product.price}')
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    # Convert image to base64 to display in HTML
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    img_str = base64.b64encode(buffer.getvalue()).decode()

    return render(request, 'products/qr.html', {'product': product, 'qr_code': img_str})