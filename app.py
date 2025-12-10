from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def kalkulator():
    a = request.args.get("a", "")
    b = request.args.get("b", "")
    op = request.args.get("op", "")

    hasil = ""

    try:
        if a and b and op:
            a = float(a)
            b = float(b)

            if op == "tambah":
                hasil = a + b
            elif op == "kurang":
                hasil = a - b
            elif op == "kali":
                hasil = a * b
            elif op == "bagi":
                hasil = a / b

    except:
        hasil = "Error perhitungan"

    return f"""
    <h2>Kalkulator Web Sederhana (PaaS Demo)</h2>

    <form method="get">
        Angka 1: <input type="number" step="any" name="a" value="{a}"><br><br>
        Angka 2: <input type="number" step="any" name="b" value="{b}"><br><br>

        Operasi:
        <select name="op">
            <option value="">Pilih</option>
            <option value="tambah">Tambah</option>
            <option value="kurang">Kurang</option>
            <option value="kali">Kali</option>
            <option value="bagi">Bagi</option>
        </select>

        <br><br>
        <button type="submit">Hitung</button>
    </form>

    <h3>Hasil: {hasil}</h3>
    """

if __name__ == "__main__":
    app.run()
