# --- Bagian 1 : Memecahkan sandi ---
pesan_rahasia = "aku adalah pencuri mesin kopi"
result = pesan_rahasia.upper()
print(result)

print("-" * 30)

# --- Bagian 2 : Penggrebekan ---
lokasi_jebakan = ["Carlton", "Parkville", "Docklands"]
target = input("Masukan lokasi yang ingin di grebek: ")
if target in lokasi_jebakan:
    print("ZONK! Ini jebakan, pencuri sudah kabur ke Sydney")
else:
    print("BINGO! Kamu menemukan mesin kopinya di sini")

    print("-" * 30)

# --- Bagian 3 : Perhitungan Denda Terakhir
denda_mencuri = 500
denda_kabur = 200
denda_bohong = 150

("total_denda") = (500 + 200 + 150)
result = (total_denda)
print(result) 

pencuri = input("Apakah pencuri mengaku? (ya/tidak): ")
if pencuri == ("ya"):
    print("Denda dipotong karena jujur: " , result - 100)
else:
    print("Denda Bertambah karena tidak kooperatif: " , result - 300)
