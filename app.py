from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    mode = data.get('mode')

    try:
        if mode == 'kalkulator':
            a = float(data.get('a', 0))
            b = float(data.get('b', 0))
            op = data.get('op', '+')
            if op == '+': res = a + b
            elif op == '-': res = a - b
            elif op == '*': res = a * b
            elif op == '/': res = a / b if b != 0 else 0
            else: res = 0
            return jsonify({'label': 'Hasil Perhitungan', 'value': res, 'detail': f'{a:,.2f} {op} {b:,.2f}'})

        elif mode == 'pendapatan':
            gaji = float(data.get('gaji', 0))
            bonus = float(data.get('bonus', 0))
            lainnya = float(data.get('lainnya', 0))
            total = gaji + bonus + lainnya
            return jsonify({'label': 'Total Pendapatan', 'value': total, 'detail': 'Akumulasi seluruh pemasukan Anda.'})

        elif mode == 'pengeluaran':
            rutin = float(data.get('rutin', 0))
            konsumsi = float(data.get('konsumsi', 0))
            lainnya = float(data.get('lainnya', 0))
            total = rutin + konsumsi + lainnya
            return jsonify({'label': 'Total Pengeluaran', 'value': total, 'detail': 'Total beban biaya periode ini.'})

        elif mode == 'saldo':
            masuk = float(data.get('masuk', 0))
            keluar = float(data.get('keluar', 0))
            sisa = masuk - keluar
            status = 'Surplus (Sehat)' if sisa >= 0 else 'Defisit'
            return jsonify({'label': 'Sisa Saldo Bersih', 'value': sisa, 'detail': f'Status arus kas: {status}'})

        elif mode == 'tabungan':
            target = float(data.get('target', 0))
            setoran = float(data.get('setoran', 1))
            bulan = target / setoran if setoran > 0 else 0
            return jsonify({'label': 'Estimasi Waktu (Bulan)', 'value': round(bulan, 1), 'is_currency': False, 'unit': 'Bulan', 'detail': f'Target Rp {target:,.0f} dengan setoran Rp {setoran:,.0f}/bulan.'})

        elif mode == 'bunga_tunggal':
            pokok = float(data.get('pokok', 0))
            rate = float(data.get('rate', 0)) / 100
            tahun = float(data.get('tahun', 0))
            bunga = pokok * rate * tahun
            total = pokok + bunga
            return jsonify({'label': 'Total Akhir (Pokok + Bunga)', 'value': total, 'detail': f'Bunga tunggal diperoleh: Rp {bunga:,.2f}'})

        elif mode == 'bunga_majemuk':
            pokok = float(data.get('pokok', 0))
            rate = float(data.get('rate', 0)) / 100
            tahun = float(data.get('tahun', 0))
            n = float(data.get('n', 12))
            total = pokok * ((1 + rate / n) ** (n * tahun))
            bunga = total - pokok
            return jsonify({'label': 'Nilai Akhir Majemuk', 'value': total, 'detail': f'Akumulasi bunga berbunga: Rp {bunga:,.2f}'})

        elif mode == 'cicilan':
            pokok = float(data.get('pokok', 0))
            rate_bulan = (float(data.get('rate', 0)) / 100) / 12
            tenor = float(data.get('tenor', 1))
            if rate_bulan > 0:
                cicilan = pokok * (rate_bulan * (1 + rate_bulan)**tenor) / ((1 + rate_bulan)**tenor - 1)
            else:
                cicilan = pokok / tenor if tenor > 0 else 0
            return jsonify({'label': 'Estimasi Cicilan / Bulan', 'value': cicilan, 'detail': f'Tenor {int(tenor)} bulan.'})

        elif mode == 'pinjaman':
            pokok = float(data.get('pokok', 0))
            rate_bulan = (float(data.get('rate', 0)) / 100) / 12
            tenor = float(data.get('tenor', 1))
            if rate_bulan > 0:
                cicilan = pokok * (rate_bulan * (1 + rate_bulan)**tenor) / ((1 + rate_bulan)**tenor - 1)
            else:
                cicilan = pokok / tenor if tenor > 0 else 0
            total_bayar = cicilan * tenor
            total_bunga = total_bayar - pokok
            return jsonify({'label': 'Total Pengembalian Pinjaman', 'value': total_bayar, 'detail': f'Total beban bunga: Rp {total_bunga:,.2f}'})

        elif mode == 'investasi':
            modal = float(data.get('modal', 0))
            setoran = float(data.get('setoran', 0))
            rate_tahun = float(data.get('rate', 0)) / 100
            tahun = int(data.get('tahun', 1))
            r_bln = rate_tahun / 12
            bln = tahun * 12
            if r_bln > 0:
                fv = modal * (1 + r_bln)**bln + setoran * (((1 + r_bln)**bln - 1) / r_bln)
            else:
                fv = modal + (setoran * bln)
            return jsonify({'label': 'Proyeksi Nilai Investasi', 'value': fv, 'detail': f'Dalam jangka waktu {tahun} tahun.'})

        elif mode == 'roi':
            modal = float(data.get('modal', 0))
            hasil = float(data.get('hasil', 0))
            laba = hasil - modal
            roi = (laba / modal * 100) if modal > 0 else 0
            return jsonify({'label': 'Return on Investment (ROI)', 'value': round(roi, 2), 'is_currency': False, 'unit': '%', 'detail': f'Laba/Rugi bersih: Rp {laba:,.2f}'})

        elif mode == 'diskon':
            harga = float(data.get('harga', 0))
            diskon = float(data.get('diskon', 0)) / 100
            potongan = harga * diskon
            akhir = harga - potongan
            return jsonify({'label': 'Harga Setelah Diskon', 'value': akhir, 'detail': f'Anda hemat sebesar: Rp {potongan:,.2f}'})

        elif mode == 'pajak':
            nominal = float(data.get('nominal', 0))
            persen = float(data.get('persen', 11)) / 100
            pajak = nominal * persen
            total = nominal + pajak
            return jsonify({'label': 'Total Bayar (+ Pajak)', 'value': total, 'detail': f'Nominal pajak ({persen*100:.1f}%): Rp {pajak:,.2f}'})

        elif mode == 'keuntungan':
            omzet = float(data.get('omzet', 0))
            hpp = float(data.get('hpp', 0))
            operasional = float(data.get('operasional', 0))
            laba = omzet - hpp - operasional
            margin = (laba / omzet * 100) if omzet > 0 else 0
            return jsonify({'label': 'Laba Bersih Usaha', 'value': laba, 'detail': f'Margin keuntungan bersih: {margin:.2f}%'})

        elif mode == 'inflasi':
            nilai = float(data.get('nilai', 0))
            rate = float(data.get('rate', 0)) / 100
            tahun = float(data.get('tahun', 0))
            masa_depan = nilai * ((1 + rate) ** tahun)
            daya_beli = nilai / ((1 + rate) ** tahun)
            return jsonify({'label': 'Setara Nilai Masa Depan', 'value': masa_depan, 'detail': f'Daya beli uang saat ini di masa depan: Rp {daya_beli:,.2f}'})

        else:
            return jsonify({'error': 'Mode tidak valid'}), 400

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
