import streamlit as st

KADAR_ZAKAT = 0.025                 # 2,5%
NISAB_PENGHASILAN = 7_640_144       # per bulan, SK Ketua BAZNAS No. 15 Tahun 2026
GRAM_NISAB_MAL = 85                 # setara 85 gram emas
HARGA_EMAS = 2_497_000              # contoh: Antam per gram, 1 Desember 2026


def rupiah(nilai):
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")


def hitung_zakat(harta_bersih, nisab):
    """Zakat 2,5% jika harta mencapai nisab, selain itu 0."""
    return harta_bersih * KADAR_ZAKAT if harta_bersih >= nisab else 0


def input_rupiah(label, nilai=0):
    angka = st.number_input(label, min_value=0, value=nilai, step=100_000)
    st.caption(rupiah(angka))
    return angka


st.set_page_config(page_title="Penghitung Zakat", page_icon="🕌")
st.title("🕌 Aplikasi Penghitung Zakat Penghasilan dan Zakat Mal")
st.caption("Tugas PTI 12")

tab1, tab2 = st.tabs(["Zakat Penghasilan", "Zakat Mal"])

with tab1:
    gaji = input_rupiah("Gaji / penghasilan per bulan (Rp)")
    lain = input_rupiah("Penghasilan lain per bulan (Rp)")
    nisab = input_rupiah("Nisab per bulan (Rp)", NISAB_PENGHASILAN)

    if st.button("Hitung Zakat Penghasilan", type="primary"):
        total = gaji + lain
        zakat = hitung_zakat(total, nisab)
        st.write(f"Total penghasilan: **{rupiah(total)}**")
        if total <= 0:
            st.warning("Isi penghasilan terlebih dahulu.")
        elif zakat > 0:
            st.success(f"Wajib zakat: {rupiah(zakat)} per bulan ({rupiah(zakat * 12)} per tahun)")
        else:
            st.info("Belum mencapai nisab, belum wajib zakat. Anda tetap dapat berinfak.")

with tab2:
    harga_emas = input_rupiah("Harga emas per gram (Rp)", HARGA_EMAS)
    uang = input_rupiah("Uang tunai, tabungan, deposito (Rp)")
    emas = st.number_input("Emas yang disimpan (gram)", min_value=0.0, step=1.0)
    investasi = input_rupiah("Surat berharga / investasi (Rp)")
    piutang = input_rupiah("Piutang yang dapat ditagih (Rp)")
    utang = input_rupiah("Utang yang jatuh tempo (Rp)")
    haul = st.checkbox("Harta sudah dimiliki selama 1 tahun (haul)")

    if st.button("Hitung Zakat Mal", type="primary"):
        bersih = uang + emas * harga_emas + investasi + piutang - utang
        nisab_mal = GRAM_NISAB_MAL * harga_emas
        st.write(f"Harta bersih: **{rupiah(bersih)}**")
        st.write(f"Nisab ({GRAM_NISAB_MAL} gram emas): **{rupiah(nisab_mal)}**")
        if harga_emas <= 0:
            st.warning("Harga emas harus lebih besar dari 0.")
        elif bersih < nisab_mal:
            st.info("Belum mencapai nisab, belum wajib zakat mal.")
        elif not haul:
            st.info("Sudah mencapai nisab, tetapi belum haul (1 tahun).")
        else:
            st.success(f"Wajib zakat mal: {rupiah(hitung_zakat(bersih, nisab_mal))}")

st.divider()
st.caption("Alat bantu belajar. Untuk kepastian hukum zakat, konsultasikan dengan BAZNAS atau ustaz.")
