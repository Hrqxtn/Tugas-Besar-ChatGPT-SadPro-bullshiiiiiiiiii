# ==============================================================================
# SIMULASI LAYANAN CHATGPT (PARADIGMA FUNGSIONAL MURNI)
# Asumsi Simulasi Waktu:
#   - 1 periode penggunaan = 5 jam
#   - 1 bulan simulasi     = 720 jam (30 hari x 24 jam)
# ==============================================================================

# ==============================================================================
# 1. DEFINISI TIPE
# ==============================================================================
# type Chat         : <pesan: string, jawaban: string>
# type RiwayatChat  : list of Chat
# type Akun         : <id: string, paket: string, kuota: integer,
#                      jamPeriode: integer, jamBulan: integer,
#                      streakBulanGratis: integer, kuponAktivasi: integer,
#                      totalKuponAktivasi: integer, streakPeriodeAman: integer,
#                      kuponReset: integer, riwayat: RiwayatChat>
# type ListAkun     : list of Akun
# type HasilOperasi : <status: boolean, pesan: string, data: ListAkun>


# ==============================================================================
# 2. PRIMITIF LIST DASAR
# ==============================================================================

# DEFINISI DAN SPESIFIKASI
# IsEmpty: list -> boolean
#   { IsEmpty(L) bernilai True jika list L kosong. }
# REALISASI
def IsEmpty(L):
    return L == []

# DEFINISI DAN SPESIFIKASI
# FirstElmt: list tidak kosong -> elemen
#   { FirstElmt(L) mengembalikan elemen pertama dari list L. }
# REALISASI
def FirstElmt(L):
    return L[0]

# DEFINISI DAN SPESIFIKASI
# Tail: list tidak kosong -> list
#   { Tail(L) mengembalikan list L tanpa elemen pertamanya. }
# REALISASI
def Tail(L):
    return L[1:]

# DEFINISI DAN SPESIFIKASI
# Konso: elemen, list -> list
#   { Konso(e, L) menghasilkan list baru dengan e sebagai elemen pertama L. }
# REALISASI
def Konso(e, L):
    return [e] + L

# DEFINISI DAN SPESIFIKASI
# Konsi: list, elemen -> list
#   { Konsi(L, e) menghasilkan list baru dengan e sebagai elemen terakhir L. }
# REALISASI
def Konsi(L, e):
    return L + [e]


# ==============================================================================
# 3. KONSTRUKTOR, SELEKTOR, DAN PREDIKAT TIPE BENTUKAN
# ==============================================================================

# --- Tipe Chat ---

# DEFINISI DAN SPESIFIKASI
# MakeChat: string, string -> Chat
#   { MakeChat(pesan, jawaban) membentuk satu entri riwayat chat. }
# REALISASI
def MakeChat(pesan, jawaban):
    return [pesan, jawaban]

# DEFINISI DAN SPESIFIKASI
# PesanChat: Chat -> string
#   { PesanChat(C) mengembalikan string pesan pengguna pada Chat C. }
# REALISASI
def PesanChat(C):
    return C[0]

# DEFINISI DAN SPESIFIKASI
# JawabanChat: Chat -> string
#   { JawabanChat(C) mengembalikan string jawaban simulasi pada Chat C. }
# REALISASI
def JawabanChat(C):
    return C[1]


# --- Tipe Akun ---

# DEFINISI DAN SPESIFIKASI
# MakeAkun: string, string, integer, integer, integer, integer, integer,
#           integer, integer, integer, RiwayatChat -> Akun
#   { MakeAkun(...) membentuk sebuah Akun baru dengan seluruh atribut lengkapnya. }
# REALISASI
def MakeAkun(idAkun, paket, kuota, jamPeriode, jamBulan,
             streakBulanGratis, kuponAktivasi, totalKuponAktivasi,
             streakPeriodeAman, kuponReset, riwayat):
    return [
        idAkun, paket, kuota, jamPeriode, jamBulan,
        streakBulanGratis, kuponAktivasi, totalKuponAktivasi,
        streakPeriodeAman, kuponReset, riwayat
    ]

# DEFINISI DAN SPESIFIKASI SELEKTOR AKUN
# Id: Akun -> string                 { Mengembalikan identitas unik akun. }
# Paket: Akun -> string              { Mengembalikan jenis paket ("GRATIS"/"BERBAYAR"). }
# Kuota: Akun -> integer             { Mengembalikan sisa kuota karakter akun. }
# JamPeriode: Akun -> integer        { Mengembalikan jam berjalan pada periode 5 jam. }
# JamBulan: Akun -> integer          { Mengembalikan jam berjalan pada bulan 720 jam. }
# StreakBulanGratis: Akun -> integer { Mengembalikan jumlah bulan gratis berturut-turut. }
# KuponAktivasi: Akun -> integer     { Mengembalikan kupon aktivasi tersimpan (0..1). }
# TotalKuponAktivasi: Akun -> integer{ Mengembalikan total kupon aktivasi yg pernah diberi (0..5). }
# StreakPeriodeAman: Akun -> integer { Mengembalikan jumlah periode 5 jam berturut-turut bersisa kuota. }
# KuponReset: Akun -> integer        { Mengembalikan jumlah kupon reset tersimpan (0..5). }
# Riwayat: Akun -> RiwayatChat       { Mengembalikan riwayat chat akun. }
# REALISASI
def Id(A): return A[0]
def Paket(A): return A[1]
def Kuota(A): return A[2]
def JamPeriode(A): return A[3]
def JamBulan(A): return A[4]
def StreakBulanGratis(A): return A[5]
def KuponAktivasi(A): return A[6]
def TotalKuponAktivasi(A): return A[7]
def StreakPeriodeAman(A): return A[8]
def KuponReset(A): return A[9]
def Riwayat(A): return A[10]


# --- Tipe HasilOperasi ---

# DEFINISI DAN SPESIFIKASI
# MakeHasil: boolean, string, ListAkun -> HasilOperasi
#   { MakeHasil(s, p, L) membentuk hasil operasi berisi status s, pesan p, dan ListAkun L. }
# REALISASI
def MakeHasil(status, pesan, data):
    return [status, pesan, data]

# DEFINISI DAN SPESIFIKASI SELEKTOR HASIL OPERASI
# StatusHasil: HasilOperasi -> boolean   { Mengembalikan status berhasil/ditolak. }
# PesanHasil: HasilOperasi -> string     { Mengembalikan pesan atau alasan penolakan. }
# DataHasil: HasilOperasi -> ListAkun    { Mengembalikan keadaan ListAkun terbaru. }
# REALISASI
def StatusHasil(H): return H[0]
def PesanHasil(H): return H[1]
def DataHasil(H): return H[2]


# --- Predikat ---

# DEFINISI DAN SPESIFIKASI
# IsGratis: Akun -> boolean
#   { IsGratis(A) bernilai True jika akun A sedang menggunakan paket gratis. }
# REALISASI
def IsGratis(A):
    return Paket(A) == "GRATIS"

# DEFINISI DAN SPESIFIKASI
# IsBerbayar: Akun -> boolean
#   { IsBerbayar(A) bernilai True jika akun A sedang menggunakan paket berbayar. }
# REALISASI
def IsBerbayar(A):
    return Paket(A) == "BERBAYAR"

# DEFINISI DAN SPESIFIKASI
# IsKuotaPenuh: Akun -> boolean
#   { IsKuotaPenuh(A) bernilai True jika sisa kuota A sama dengan kuota maksimal paketnya. }
# REALISASI
def IsKuotaPenuh(A):
    return Kuota(A) == KuotaMaks(Paket(A))

# DEFINISI DAN SPESIFIKASI
# IsIdTerdaftar: ListAkun, string -> boolean
#   { IsIdTerdaftar(L, idAkun) bernilai True jika idAkun sudah ada di dalam L. }
# REALISASI
def IsIdTerdaftar(L, idAkun):
    if IsEmpty(L):
        return False
    elif Id(FirstElmt(L)) == idAkun:
        return True
    else:
        return IsIdTerdaftar(Tail(L), idAkun)


# ==============================================================================
# 4. FUNGSI ANTARA (HELPER REKURSIF)
# ==============================================================================

# DEFINISI DAN SPESIFIKASI
# KuotaMaks: string -> integer
#   { KuotaMaks(paket) mengembalikan 1000 jika paket = "GRATIS" dan 100000 jika "BERBAYAR". }
# REALISASI
def KuotaMaks(paket):
    if paket == "GRATIS":
        return 1000
    else:
        return 100000

# DEFINISI DAN SPESIFIKASI
# PanjangString: string -> integer
#   { PanjangString(s) menghitung jumlah karakter pada string s (termasuk spasi dan
#     tanda baca) secara rekursif tanpa fungsi bawaan len(). }
# REALISASI
def PanjangString(s):
    if s == "":
        return 0
    else:
        return 1 + PanjangString(s[1:])

# DEFINISI DAN SPESIFIKASI
# BuatJawaban: string -> string
#   { BuatJawaban(teks) menghasilkan string jawaban simulasi sepanjang 4n karakter
#     (untuk setiap 1 karakter c menghasilkan 4 karakter ">c_c"). }
# REALISASI
def BuatJawaban(teks):
    if teks == "":
        return ""
    else:
        return ">" + teks[0] + "_" + teks[0] + BuatJawaban(teks[1:])

# DEFINISI DAN SPESIFIKASI
# CariAkun: ListAkun, string -> Akun
#   { CariAkun(L, idAkun) mengembalikan Akun dengan identitas idAkun dari L.
#     Prasyarat: IsIdTerdaftar(L, idAkun) = True. }
# REALISASI
def CariAkun(L, idAkun):
    if Id(FirstElmt(L)) == idAkun:
        return FirstElmt(L)
    else:
        return CariAkun(Tail(L), idAkun)

# DEFINISI DAN SPESIFIKASI
# UpdateAkun: ListAkun, Akun -> ListAkun
#   { UpdateAkun(L, akunBaru) menghasilkan ListAkun baru dengan mengganti elemen
#     yang memiliki Id sama dengan Id(akunBaru) tanpa mengubah list lama. }
# REALISASI
def UpdateAkun(L, akunBaru):
    if IsEmpty(L):
        return []
    elif Id(FirstElmt(L)) == Id(akunBaru):
        return Konso(akunBaru, Tail(L))
    else:
        return Konso(FirstElmt(L), UpdateAkun(Tail(L), akunBaru))

# DEFINISI DAN SPESIFIKASI
# ProsesAkhirPeriode: Akun -> Akun
#   { ProsesAkhirPeriode(A) memproses selesainya satu periode 5 jam: mengecek sisa
#     kuota untuk streak periode aman & bonus kupon reset (maks 5 tersimpan),
#     memulihkan kuota penuh, dan mereset jamPeriode menjadi 0. }
# REALISASI
def ProsesAkhirPeriode(A):
    if Kuota(A) > 0:
        if StreakPeriodeAman(A) + 1 == 5:
            if KuponReset(A) < 5:
                return MakeAkun(
                    Id(A), Paket(A), KuotaMaks(Paket(A)),
                    0, JamBulan(A), StreakBulanGratis(A),
                    KuponAktivasi(A), TotalKuponAktivasi(A),
                    0, KuponReset(A) + 1, Riwayat(A)
                )
            else:
                return MakeAkun(
                    Id(A), Paket(A), KuotaMaks(Paket(A)),
                    0, JamBulan(A), StreakBulanGratis(A),
                    KuponAktivasi(A), TotalKuponAktivasi(A),
                    0, KuponReset(A), Riwayat(A)
                )
        else:
            return MakeAkun(
                Id(A), Paket(A), KuotaMaks(Paket(A)),
                0, JamBulan(A), StreakBulanGratis(A),
                KuponAktivasi(A), TotalKuponAktivasi(A),
                StreakPeriodeAman(A) + 1, KuponReset(A), Riwayat(A)
            )
    else:
        return MakeAkun(
            Id(A), Paket(A), KuotaMaks(Paket(A)),
            0, JamBulan(A), StreakBulanGratis(A),
            KuponAktivasi(A), TotalKuponAktivasi(A),
            0, KuponReset(A), Riwayat(A)
        )

# DEFINISI DAN SPESIFIKASI
# ProsesAkhirBulan: Akun -> Akun
#   { ProsesAkhirBulan(A) memproses selesainya 1 bulan simulasi (720 jam):
#     mengembalikan kuota penuh, membatalkan periode berjalan (jamPeriode = 0),
#     memutus streakPeriodeAman = 0, dan mereset jamBulan = 0.
#     Pada paket gratis, menambah streakBulanGratis dan memberi 1 kupon aktivasi
#     tiap 5 bulan (jika kupon tersimpan = 0 dan total pemberian < 5).
#     Pada paket berbayar, mengembalikan akun ke paket gratis tanpa menambah streak gratis. }
# REALISASI
def ProsesAkhirBulan(A):
    if IsGratis(A):
        if StreakBulanGratis(A) + 1 == 5:
            if KuponAktivasi(A) == 0 and TotalKuponAktivasi(A) < 5:
                return MakeAkun(
                    Id(A), "GRATIS", 1000,
                    0, 0, 0,
                    1, TotalKuponAktivasi(A) + 1,
                    0, KuponReset(A), Riwayat(A)
                )
            else:
                return MakeAkun(
                    Id(A), "GRATIS", 1000,
                    0, 0, 0,
                    KuponAktivasi(A), TotalKuponAktivasi(A),
                    0, KuponReset(A), Riwayat(A)
                )
        else:
            return MakeAkun(
                Id(A), "GRATIS", 1000,
                0, 0, StreakBulanGratis(A) + 1,
                KuponAktivasi(A), TotalKuponAktivasi(A),
                0, KuponReset(A), Riwayat(A)
            )
    else:
        return MakeAkun(
            Id(A), "GRATIS", 1000,
            0, 0, 0,
            KuponAktivasi(A), TotalKuponAktivasi(A),
            0, KuponReset(A), Riwayat(A)
        )

# DEFINISI DAN SPESIFIKASI
# MajuWaktuAkun: Akun, integer -> Akun
#   { MajuWaktuAkun(A, jam) memajukan waktu simulasi akun A sebesar 'jam' secara
#     rekursif dengan melompat ke batas kejadian terdekat (akhir periode 5 jam
#     atau akhir bulan 720 jam). Prasyarat: jam >= 0. }
# REALISASI
def MajuWaktuAkun(A, jam):
    if jam == 0:
        return A
    elif jam < (5 - JamPeriode(A)) and jam < (720 - JamBulan(A)):
        return MakeAkun(
            Id(A), Paket(A), Kuota(A),
            JamPeriode(A) + jam, JamBulan(A) + jam,
            StreakBulanGratis(A), KuponAktivasi(A),
            TotalKuponAktivasi(A), StreakPeriodeAman(A),
            KuponReset(A), Riwayat(A)
        )
    elif (720 - JamBulan(A)) <= (5 - JamPeriode(A)):
        return MajuWaktuAkun(
            ProsesAkhirBulan(A),
            jam - (720 - JamBulan(A))
        )
    else:
        return MajuWaktuAkun(
            ProsesAkhirPeriode(
                MakeAkun(
                    Id(A), Paket(A), Kuota(A),
                    5, JamBulan(A) + (5 - JamPeriode(A)),
                    StreakBulanGratis(A), KuponAktivasi(A),
                    TotalKuponAktivasi(A), StreakPeriodeAman(A),
                    KuponReset(A), Riwayat(A)
                )
            ),
            jam - (5 - JamPeriode(A))
        )


# ==============================================================================
# 5. FUNGSI UTAMA (OPERASI SISTEM)
# ==============================================================================

# DEFINISI DAN SPESIFIKASI
# DaftarAkun: ListAkun, string -> HasilOperasi
#   { DaftarAkun(L, idAkun) mendaftarkan akun baru beridentitas idAkun dengan paket
#     gratis, kuota 1000, tanpa kupon dan tanpa riwayat. Ditolak jika idAkun kosong
#     atau sudah terdaftar di L. }
# REALISASI
def DaftarAkun(L, idAkun):
    if idAkun == "":
        return MakeHasil(False, "Ditolak: Identitas akun tidak boleh kosong.", L)
    elif IsIdTerdaftar(L, idAkun):
        return MakeHasil(False, "Ditolak: Identitas akun sudah digunakan.", L)
    else:
        return MakeHasil(
            True,
            "Berhasil: Akun berhasil didaftarkan pada paket GRATIS.",
            Konsi(L, MakeAkun(idAkun, "GRATIS", 1000, 0, 0, 0, 0, 0, 0, 0, []))
        )

# DEFINISI DAN SPESIFIKASI
# AktivasiBerbayar: ListAkun, string, integer, boolean -> HasilOperasi
#   { AktivasiBerbayar(L, idAkun, nominal, statusBayar) mengaktifkan paket berbayar
#     1 bulan (kuota 100000) jika nominal = 500000 dan statusBayar = True.
#     Ditolak jika akun tidak ditemukan, paket berbayar masih aktif, nominal tidak
#     tepat, atau pembayaran gagal. }
# REALISASI
def AktivasiBerbayar(L, idAkun, nominal, statusBayar):
    if not IsIdTerdaftar(L, idAkun):
        return MakeHasil(False, "Ditolak: Akun tidak ditemukan.", L)
    elif IsBerbayar(CariAkun(L, idAkun)):
        return MakeHasil(False, "Ditolak: Paket berbayar masih aktif.", L)
    elif nominal != 500000:
        return MakeHasil(False, "Ditolak: Nominal pembayaran harus tepat Rp500.000.", L)
    elif not statusBayar:
        return MakeHasil(False, "Ditolak: Status pembayaran gagal.", L)
    else:
        return MakeHasil(
            True,
            "Berhasil: Paket BERBAYAR aktif selama 1 bulan simulasi.",
            UpdateAkun(
                L,
                MakeAkun(
                    Id(CariAkun(L, idAkun)), "BERBAYAR", 100000,
                    0, 0, 0,
                    KuponAktivasi(CariAkun(L, idAkun)),
                    TotalKuponAktivasi(CariAkun(L, idAkun)),
                    0, KuponReset(CariAkun(L, idAkun)),
                    Riwayat(CariAkun(L, idAkun))
                )
            )
        )

# DEFINISI DAN SPESIFIKASI
# PindahKeGratis: ListAkun, string -> HasilOperasi
#   { PindahKeGratis(L, idAkun) mengganti paket akun menjadi GRATIS tanpa pengembalian
#     uang. Memulihkan kuota penuh, membatalkan periode berjalan, dan memutus streak
#     periode aman tanpa menghapus kupon tersimpan. Ditolak jika akun tidak ada atau
#     sudah berada di paket GRATIS. }
# REALISASI
def PindahKeGratis(L, idAkun):
    if not IsIdTerdaftar(L, idAkun):
        return MakeHasil(False, "Ditolak: Akun tidak ditemukan.", L)
    elif IsGratis(CariAkun(L, idAkun)):
        return MakeHasil(False, "Ditolak: Akun sudah menggunakan paket GRATIS.", L)
    else:
        return MakeHasil(
            True,
            "Berhasil: Paket diubah ke GRATIS tanpa pengembalian uang.",
            UpdateAkun(
                L,
                MakeAkun(
                    Id(CariAkun(L, idAkun)), "GRATIS", 1000,
                    0, 0, 0,
                    KuponAktivasi(CariAkun(L, idAkun)),
                    TotalKuponAktivasi(CariAkun(L, idAkun)),
                    0, KuponReset(CariAkun(L, idAkun)),
                    Riwayat(CariAkun(L, idAkun))
                )
            )
        )

# DEFINISI DAN SPESIFIKASI
# KirimChat: ListAkun, string, string -> HasilOperasi
#   { KirimChat(L, idAkun, teks) mengirim pesan sepanjang n karakter, menghasilkan
#     jawaban sepanjang 4n karakter, mengurangi kuota sebesar 5n karakter, dan
#     mencatatnya ke riwayat. Ditolak jika akun tidak ada, teks kosong, atau
#     sisa kuota < 5n. }
# REALISASI
def KirimChat(L, idAkun, teks):
    if not IsIdTerdaftar(L, idAkun):
        return MakeHasil(False, "Ditolak: Akun tidak ditemukan.", L)
    elif PanjangString(teks) == 0:
        return MakeHasil(False, "Ditolak: Input chat tidak boleh kosong.", L)
    elif Kuota(CariAkun(L, idAkun)) < 5 * PanjangString(teks):
        return MakeHasil(False, "Ditolak: Kuota karakter tidak mencukupi.", L)
    else:
        return MakeHasil(
            True,
            "Berhasil: Chat terkirim dan jawaban simulasi telah dibuat.",
            UpdateAkun(
                L,
                MakeAkun(
                    Id(CariAkun(L, idAkun)),
                    Paket(CariAkun(L, idAkun)),
                    Kuota(CariAkun(L, idAkun)) - 5 * PanjangString(teks),
                    JamPeriode(CariAkun(L, idAkun)),
                    JamBulan(CariAkun(L, idAkun)),
                    StreakBulanGratis(CariAkun(L, idAkun)),
                    KuponAktivasi(CariAkun(L, idAkun)),
                    TotalKuponAktivasi(CariAkun(L, idAkun)),
                    StreakPeriodeAman(CariAkun(L, idAkun)),
                    KuponReset(CariAkun(L, idAkun)),
                    Konsi(Riwayat(CariAkun(L, idAkun)), MakeChat(teks, BuatJawaban(teks)))
                )
            )
        )

# DEFINISI DAN SPESIFIKASI
# RedeemKuponAktivasi: ListAkun, string -> HasilOperasi
#   { RedeemKuponAktivasi(L, idAkun) menukar 1 kupon aktivasi untuk mengaktifkan
#     paket BERBAYAR 1 bulan seharga Rp0. Ditolak jika akun tidak ditemukan,
#     tidak sedang di paket GRATIS, atau tidak memiliki kupon aktivasi. }
# REALISASI
def RedeemKuponAktivasi(L, idAkun):
    if not IsIdTerdaftar(L, idAkun):
        return MakeHasil(False, "Ditolak: Akun tidak ditemukan.", L)
    elif not IsGratis(CariAkun(L, idAkun)):
        return MakeHasil(False, "Ditolak: Kupon aktivasi hanya dapat digunakan pada paket GRATIS.", L)
    elif KuponAktivasi(CariAkun(L, idAkun)) == 0:
        return MakeHasil(False, "Ditolak: Akun tidak memiliki kupon aktivasi.", L)
    else:
        return MakeHasil(
            True,
            "Berhasil: Kupon aktivasi ditukar, paket BERBAYAR aktif 1 bulan.",
            UpdateAkun(
                L,
                MakeAkun(
                    Id(CariAkun(L, idAkun)), "BERBAYAR", 100000,
                    0, 0, 0,
                    KuponAktivasi(CariAkun(L, idAkun)) - 1,
                    TotalKuponAktivasi(CariAkun(L, idAkun)),
                    0, KuponReset(CariAkun(L, idAkun)),
                    Riwayat(CariAkun(L, idAkun))
                )
            )
        )

# DEFINISI DAN SPESIFIKASI
# RedeemKuponReset: ListAkun, string -> HasilOperasi
#   { RedeemKuponReset(L, idAkun) menukar 1 kupon reset (berlaku di kedua paket)
#     untuk mengembalikan kuota penuh, membatalkan periode berjalan, dan memutus
#     streak periode aman. Ditolak jika akun tidak ada, kupon = 0, atau kuota penuh. }
# REALISASI
def RedeemKuponReset(L, idAkun):
    if not IsIdTerdaftar(L, idAkun):
        return MakeHasil(False, "Ditolak: Akun tidak ditemukan.", L)
    elif KuponReset(CariAkun(L, idAkun)) == 0:
        return MakeHasil(False, "Ditolak: Akun tidak memiliki kupon reset.", L)
    elif IsKuotaPenuh(CariAkun(L, idAkun)):
        return MakeHasil(False, "Ditolak: Kuota sudah penuh, kupon reset tidak diperlukan.", L)
    else:
        return MakeHasil(
            True,
            "Berhasil: Kupon reset digunakan, kuota kembali penuh.",
            UpdateAkun(
                L,
                MakeAkun(
                    Id(CariAkun(L, idAkun)),
                    Paket(CariAkun(L, idAkun)),
                    KuotaMaks(Paket(CariAkun(L, idAkun))),
                    0,
                    JamBulan(CariAkun(L, idAkun)),
                    StreakBulanGratis(CariAkun(L, idAkun)),
                    KuponAktivasi(CariAkun(L, idAkun)),
                    TotalKuponAktivasi(CariAkun(L, idAkun)),
                    0,
                    KuponReset(CariAkun(L, idAkun)) - 1,
                    Riwayat(CariAkun(L, idAkun))
                )
            )
        )

# DEFINISI DAN SPESIFIKASI
# MajuWaktu: ListAkun, string, integer -> HasilOperasi
#   { MajuWaktu(L, idAkun, jam) memajukan waktu simulasi akun sebesar 'jam' jam.
#     Ditolak jika akun tidak ditemukan atau jam <= 0. }
# REALISASI
def MajuWaktu(L, idAkun, jam):
    if not IsIdTerdaftar(L, idAkun):
        return MakeHasil(False, "Ditolak: Akun tidak ditemukan.", L)
    elif jam <= 0:
        return MakeHasil(False, "Ditolak: Durasi perpindahan waktu harus lebih dari 0 jam.", L)
    else:
        return MakeHasil(
            True,
            "Berhasil: Waktu simulasi akun telah dimajukan.",
            UpdateAkun(L, MajuWaktuAkun(CariAkun(L, idAkun), jam))
        )