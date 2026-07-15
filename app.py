from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'chope_secret_key'  # Diperlukan untuk fitur flash message (validasi)

# Mock Data Produk sesuai dengan screenshot Figma kamu
PRODUK_DATA = {
    1: {
        "id": 1,
        "nama": "Chopé Original",
        "harga": 15000,
        "deskripsi": "Chope Chocopie mini hadir dengan isian cokelat lumer, tekstur lembut dan rasa bikin nagih. Cocok untuk semua momen-ngemil santai, bekal kerja, hingga hampers istimewa.",
        "gambar": "chope_original.jpeg"
    },
    2: {
        "id": 2,
        "nama": "Chopé Strawberry",
        "harga": 18000,
        "deskripsi": "Paduan kelezatan biskuit lembut dengan isian marshmallow kenyal dan selai strawberry asam-manis yang segar dibalut cokelat pink premium.",
        "gambar": "chope_strawberry.jpeg"
    },
    3: {
        "id": 3,
        "nama": "Chopé Dark Box",
        "harga": 25000,
        "deskripsi": "Varian premium bagi pencinta cokelat sejati. Dibuat dengan dark chocolate murni berkadar kakao tinggi untuk rasa yang intens, tidak terlalu manis, dan elegan.",
        "gambar": "chope_dark_box.jpeg"
    }
}

@app.route('/')
def home():
    # Mengambil produk pertama sebagai produk unggulan di Beranda
    unggulan = PRODUK_DATA[1]
    return render_template('index.html', produk=unggulan)

@app.route('/products')
def products():
    return render_template('produk.html', daftar_produk=PRODUK_DATA.values())

@app.route('/product/<int:product_id>')
def detail(product_id):
    produk = PRODUK_DATA.get(product_id)
    if not produk:
        flash("Produk tidak ditemukan!", "danger")
        return redirect(url_for('products'))
    return render_template('detail.html', produk=produk)

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    # Ambil info produk yang mau dibeli dari query parameter (jika ada)
    product_id = request.args.get('product_id', type=int)
    produk_pilihan = PRODUK_DATA.get(product_id) if product_id else None

    if request.method == 'POST':
        # Mengambil data dari form checkout
        nama = request.form.get('nama').strip()
        alamat = request.form.get('alamat').strip()
        nohp = request.form.get('nohp').strip()
        pembayaran = request.form.get('pembayaran')

        # Backend Validation (Ketentuan Tugas No. 4)
        errors = []
        if not nama:
            errors.append("Nama lengkap wajib diisi.")
        if not alamat or len(alamat) < 10:
            errors.append("Alamat pengiriman minimal harus 10 karakter.")
        if not nohp or not nohp.isdigit() or len(nohp) < 10:
            errors.append("Nomor HP harus berupa angka dan minimal 10 digit.")
        if not pembayaran:
            errors.append("Silakan pilih metode pembayaran.")

        if errors:
            for error in errors:
                flash(error, "danger")
            return render_template('checkout.html', produk=produk_pilihan, form_data=request.form)
        
        # Jika lolos validasi
        flash(f"Terima kasih {nama}! Pesananmu sedang diproses.", "success")
        return redirect(url_for('home'))

    return render_template('checkout.html', produk=produk_pilihan, form_data={})

if __name__ == '__main__':
    app.run(debug=True)