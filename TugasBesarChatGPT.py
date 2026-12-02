# nama project : Tugas besar Daspro
# Nama/NIM pembuat : kamil Suriahade, Rayyan andi, Joshua Arga, Alvaro

# ================================================ Simulasi layanan ChatGPT
# Misalkan Simulasi penggunaan periode adalah 5 jam ( standar AI zaman sekarang periodenya 5jam )
# dan simulasi penggunaan bulanan adalah 720jam (30hari x 24jam )

# ===================================================================================== Definisi Tipe
# type Chat       : <pesan:str, jawaban:str>
type Chat = tuple[str, str]
# type ChatLog    : list of Chat
type ChatLog = list[Chat]
# type Account    : <uid:str, paket:str, kuota:int, PeriodeJam:int, JamBulan:int, StreakBulanGratis:int, KuponAktivasi:int, TotalKuponAktivasi:int, StreakSafePeriod:int, KuponReset:int, log:ChatLog>
type Account = tuple[str, str, int, int, int, int, int, int, int, int, ChatLog]
# type ListAccount   : list of Account
type ListAccount = list[Account]
# type OperationResult:<status:bool, pesan:str, data:ListAccount>
type OperationResult = tuple[bool, str, ListAccount]

# ======================================================================================= Primitif List dasar
# DEFINISI DAN SPESIFIKASI KONSTRUKTOR
# Konso : Element, List -> List
# Realisasi :
def Konso(E,L: list) -> list:
    """
    {Konso(e, L) menghasilkan sebuah list dari e dan L dengan e sebagai elemen pertama dari L.}
    """
    return [E] + L

# Konsi : Element, List -> List
# Realisasi:
def Konsi(E,L: list) -> list:
    """
    {Konsi(e, L) menghasilkan sebuah list dari e dan L dengan e sebagai elemen terakhir dari L.}
    """
    return L + [E]

# DEFINISI DAN SPESIFIKASI SELEKTOR
# Realisasi :
def FirstElmt(L: list):
    """
    FirstElmt(L) : List tidak kosong -> Element {FirstElmt(L) mengembalikan element pertama dari L.}
    """
    return L[0]

# LastElmt(L) : List tidak kosong -> Element
# Realisasi:
def LastElmt(L: list):
    """
    {LastElmt(L) mengembalikan element terakhir dari L.}
    """
    return L[-1]

# Head(L): List tidak kosong -> List
# REALISASI:
def Head(L:list)-> list :
    """
    {Head(L) mengembalikan list L tanpa elemen terakhir dari L; dapat menghasilkan list kosong.}
    """
    return L[:-1]

# Tail(L): List tidak kosong -> List
# REALISASI:
def Tail(L:list) -> list :
    """
    {Tail(L) mengembalika list L tanpa elemen pertama dari L; dapat menghasilkan list kosong.}
    """
    return L[1:]

# DEFINISI DAN SPESIFIKASI PREDIKAT
# isEmpty(L): List -> boolean
# REALISASI:
def isEmpty(L : list)-> bool:
    """
    {isEmpty(L) bernilai True jika List merupakan list kosong.}
    """
    return L == []

# IsOneElmt(L): List -> boolean
# REALISASI:
def IsOneElmt(L: list) -> bool:
    """
    {IsOneElmt(L) bernilai True jika List hanya memiliki tepat satu elemen.}
    """
    if isEmpty(L):
        return False
    else:
        return Tail(L)==[] and Head(L)==[]

# DEFINISI DAN SPESIFIKASI FUNGSI LAIN
# NbElmt(L) : List -> Integer
# REALISASI:
def NbElmt(L: list) -> int:
    """
    Elmt(L) menghasilkan banyaknya elemen dalam list.}
    """
    if isEmpty(L):
        return 0
    else:
        return 1 + NbElmt(Tail(L))

#===================================================================================== Konstruktor, Selektor dan Tipe bentukan
# ----------------------------------------------------------------------------------------------------- Tipe Chat
# Definisi dan Spesifikasi
# MakeChat : string, string -> Chat
# Realisasi
def MakeChat(pesan:str, jawaban:str) -> Chat:
    """
    MakeChat(pesan, jawaban) membentuk satu entri ke ChatLog/Riwayat Chat
    """
    return (pesan, jawaban)

# PesanChat: Chat -> string
# Realisasi
def PesanChat(C: Chat) -> str:
    """
    PesanChat(C) mengembalikan string pesan pengguna ke Chat C
    """
    return C[0]

# AnswerChat : Chat -> string
# Realisasi
def AnswerChat(C: Chat) -> str:
    """
    AnswerChat(C) mengembalikan string jawaban simulasi ke Chat C
    """    
    return C[1]

#------------------------------------------------------------------------------------------------------- Tipe Account
# Definisi dan Spesifikasi 

def MakeAccount(uid, paket, kuota, PeriodeJam, JamBulan, StreakBulanGratis, KuponAktivasi, TotalKuponAktivasi, StreakSafePeriod, KuponReset, Log) -> Account:
    """
    MakeAccount : string, string, integer, integer, integer, integer, integer, integer, integer, integer, ChatLog -> Account
        { MakeAccount(...) membentuk sebuah Akun baru dengan seluruh atribut lengkapnya. }
    """
    return (uid, paket, kuota, PeriodeJam, JamBulan, StreakBulanGratis, KuponAktivasi, TotalKuponAktivasi, StreakSafePeriod, KuponReset, Log)

# Definisi dan Spesifikasi Selektor Account :
# uid: Account -> string
# Realisasi 
def uid(A: Account) -> str:
    """
    Mengembalikan identitas unik account
    """
    return A[0]

# Paket : Account -> string
# Realisasi
def Paket(A: Account) -> str:
    """
    Mengembalikan jenis paket ("Gratis"/"Paid")
    """ 
    return A[1]

# Kuota : Account -> int
# Realisasi
def kuota(A: Account) -> int:
    """
    Mengembalikan sisa kuota yang dimiliki Account
    """
    return A[2]

# JamPeriode : Account -> int
# Realisasi
def JamPeriode(A: Account) -> int:
    """
    Mengembalikan Jam berjalan pada periode 5 jam
    """
    return A[3]

# JamBulan : Account -> int
# Realisasi 
def JamBulan(A: Account) -> int:
    """
    Mengembalikan jam berjalan pada periode 720 jam dalam sebulan
    """
    return A[4]

# StreakBulanGratis : Account -> int
# Realisasi
def StreakBulanGratis(A: Account) -> int:
    """
    Mengembalikan banyaknya jumlah bulan dengan paket gratis berturut turut (streak)
    """
    return A[5]

# KuponAktivasi : Account -> int
# Realisasi 
def KuponAktivasi(A: Account) -> int:
    """
    Mengembalikan kupon aktivasi yang tersimpan (0..1)
    """
    return A[6]

# TotalKuponAktivasi : Account -> int
# Realisasi 
def TotalKuponAktivasi(A: Account) -> int:
    """
    Mengembalikan banyaknya kupon aktivasi yang pernah didapat (0..5)
    """
    return A[7]

# StreakSafePeriod : Account -> int
# Realisasi
def StreakSafePeriod(A: Account) -> int:
    """
    Mengembalikan berapa banyak jumlah periode 5 jam berturut-turut dan sisa kuota yang dimiliki, streak akan aman dan bertambah jika sisa kuota dalam periode 5 jam masih ada, dan streak akan hancur jika kuota dalam periode 5 jam habis ( tak bisa chat dengan AI lagi )
    """
    return A[8]

# KuponReset : Account -> int
# Realisasi
def KuponReset(A: Account) -> int:
    """
    Mengembalikan jumlah kupon reset yang dimiliki (0..5)
    """
    return A[9]

# Log : Account -> ChatLog
# Realisasi 
def Log(A: Account) -> ChatLog:
    """
    Mengembalikan riwayat chat dari akun
    """
    return A[10]

# --------------------------------------------------------------------------------------------------------Tipe HasilOperasi
# MakeHasil : boolean, string, ListAccount -> OperationResult
# Realisasi
def  MakeHasil(status:bool, pesan:str, data:ListAccount) -> OperationResult:
    """
    MakeHasil(s, p, L) membentuk hasil operasi berisi status s, pesan p, dan ListAccount L.
    """
    return (status, pesan, data)

# ------------------------------------------------------------------------------------------------------- Selektor Hasil Operasi
# Status Hasil : HasilOperasi -> Boolean
# Realisasi
def StatusHasil(H)-> bool:
    """
    mengembalikan status berhasil/ditolak
    """
    return H[0]

# PesanHasil : HasilOperasi -> string
# Realisasi 
def PesanHasil(H)->str:
    """
    Mengembalikan pesan atau alasan penolakan
    """
    return H[1]

# DataHasil : HasilOperasi -> ListAccount
# Realisasi 
def DataHasil(H):
    """
    Mengembalikan keadaan ListAccount terbaru
    """
    return H[2]

# ------------------------------------------------------------------------------------------------------ Predikat
# Definisi dan Spesifikasi
# IsGratis : Account -> boolean
# Realisasi
def IsGratis(A)->bool:
    """
    IsGratis(A) bernilai True jika Account menggunakan paket gratis
    """
    return Paket(A)=="Gratis"

# IsPaid : Account -> boolean
# Realisasi
def IsPaid(A)-> bool:
    """
    IsPaid(A) bernilai True jika Account menggunakan paket berbayar
    """
    return Paket(A)=="Paid"

# IsKuotaPenuh : Account -> boolean
# Realisasi
def IsKuotaPenuh(A)-> bool:
    """
    IsKuotaPenuh(A) bernilai True jika sisa kuota (A) Account sama dengan kuota maksimal paketnya
    """
    return kuota(A)==KuotaMaks(Paket(A))

# IsRegistered : ListAccount, String -> boolean
# Realisasi
def IsRegistered(L, uidAccount)-> bool:
    """
    IsRegistered(L, uidAccount) bernilai True jika uidAccount sudah ada di dalam L (list)
    """
    if isEmpty(L):
        return False
    elif uid(FirstElmt(L))==uidAccount:
        return True
    else:
        return IsRegistered(Tail(L), uidAccount)

# =============================================================================================== Fungsi Antara
# Definisi dan Spesifikasi
# KuotaMaks : string -> int
# Realisasi
def KuotaMaks(paket)-> int:
    """
    KuotaMaks(Paket) mengembalikan 1000 jika paket = "Gratis" dan 100000 jika Paket = "Paid"
    """
    if paket=="Gratis":
        return 1000
    else :
        return 100000

# PanjangString : string -> int
# Realisasi 
def PanjangString(s)-> int:
    """
    PanjangString(s) menghitung jumlah karakter pada string s termasuk spasi dan tanda baca
    """
    if s=="":
        return 0
    else :
        return 1 + PanjangString(s[1:])

# BuatJawaban : str -> str
# Realisasi
def BuatJawaban(teks)-> str:
    """
    BuatJawaban(teks) menghasilkan string simulasi sepanjang 4n karakter, untuk setiap 1 karakter c menghasilkan 4 karakter ( hai -> hhhhaaaaiiii )
    """
    if teks=="":
        return ""
    else:
        return (teks[0]*4)+BuatJawaban(teks[1:])

# FindAccount : ListAccount, string -> Account
# Realisasi
def FindAccount(L, uidAccount):
    """
    FindAccount(L, uidAccount) mengembalikan Account dengan identitas uidAccount dari L dengan syarat IsRegistered(L, uidAccount) = True
    """
    if uid(FirstElmt(L))==uidAccount:
        return FirstElmt(L)
    else :
        return FindAccount(Tail(L), uidAccount)

# UpdateAccount : ListAccount, Account -> ListAccount
# Realisasi
def UpdateAccount(L, NewAccount):
    """
    UpdateAccount(L, NewAccount) menghasilkan ListAccount baru dengan mengganti elemen uid yang sama dengan uid(NewAccount) tanpa mengubah List lama
    """
    if isEmpty(L):
        return []
    elif uid(FirstElmt(L))==uid(NewAccount):
        return Konso(NewAccount, Tail(L))
    else:
        return Konso(FirstElmt(L), UpdateAccount(Tail(L), NewAccount))

# ProsesAkhirPeriode : Account -> Account 
# Realisasi
def ProsesAkhirPeriode(A):
    """
    ProsesAkhirPeriode(A) memproses selesainya satu periode 5 jam: mengecek sisa kuota untuk streak periode aman & bonus kupon reset (maks 5 tersimpan), memulihkan kuota penuh, dan mereset PeriodeJam menjadi 0
    """
    if kuota(A)>0 and StreakSafePeriod(A)+1==5 and KuponReset(A)<5:
        return MakeAccount(uid(A), Paket(A), KuotaMaks(Paket(A)), 0, JamBulan(A), StreakBulanGratis(A), KuponAktivasi(A), TotalKuponAktivasi(A), 0, KuponReset(A)+1, Log(A))
    elif kuota(A)>0 and StreakSafePeriod(A)+1<5:
        return MakeAccount(uid(A), Paket(A), KuotaMaks(Paket(A)), 0, JamBulan(A), StreakBulanGratis(A), KuponAktivasi(A), TotalKuponAktivasi(A), StreakSafePeriod(A)+1, KuponReset(A), Log(A))
    else:
        return MakeAccount(uid(A), Paket(A), KuotaMaks(Paket(A)), 0, JamBulan(A), StreakBulanGratis(A), KuponAktivasi(A), TotalKuponAktivasi(A), 0, KuponReset(A), Log(A))

# ProsesAkhirBulan : Account -> Account
# Realisasi
def ProsesAkhirBulan(A):
    """
    ProsesAkhirBulan(A) memproses selesainya 1 bulan simulasi (720 jam):
    mengembalikan kuota penuh, membatalkan periode berjalan (jamPeriode = 0),
    memutus streakPeriodeAman = 0, dan mereset jamBulan = 0.
    Pada paket gratis, menambah streakBulanGratis dan memberi 1 kupon aktivasi
    tiap 5 bulan (jika kupon tersimpan = 0 dan total pemberian < 5).
    Pada paket berbayar, mengembalikan akun ke paket gratis tanpa menambah streak gratis
    """
    if IsGratis(A) and StreakBulanGratis(A)+1==5 and KuponAktivasi(A)==0 and TotalKuponAktivasi(A)<5:
        return MakeAccount(uid(A), "Gratis",1000,0,0,0,1,TotalKuponAktivasi(A)+1,0,KuponReset(A),Log(A))
    elif IsGratis(A) and StreakBulanGratis(A)+1<5:
        return MakeAccount(uid(A), "Gratis", 1000,0,0, StreakBulanGratis(A)+1, KuponAktivasi(A), TotalKuponAktivasi(A), 0,KuponReset(A), Log(A))
    else:
        return MakeAccount(uid(A), "Gratis", 1000,0,0,0,KuponAktivasi(A), TotalKuponAktivasi(A), 0, KuponReset(A), Log(A))

# TambahJam : Account, int >= 0 -> Account
# Realisasi
def TambahJam(A, j):
    """
    TambahJam(A, j) menghasilkan Akun baru dengan nilai JamPeriode dan JamBulan masing-masing bertambah sebesar j jam, tanpa mengubah atribut akun lainnya.
    Prasyarat: j >= 0, JamPeriode(A) + j <= 5, dan JamBulan(A) + j <= 720.
    """
    return MakeAccount(uid(A), Paket(A), kuota(A), JamPeriode(A)+j, JamBulan(A)+j, StreakBulanGratis(A), KuponAktivasi(A), TotalKuponAktivasi(A), StreakSafePeriod(A), KuponReset(A), Log(A))


# MajuWaktu : Account, int -> Account
# Realisasi 
def MajuWaktu(A, Jam):
    """
    MajuWaktu(A, Jam) memajukan waktu simulasi akun A sebesar 'Jam' secara rekursif dengan melompat ke batas kejadian terdekat (akhir periode 5 jam atau akhir bulan 720 jam). Prasyarat: Jam >= 0.
    """
    if Jam == 0:
        return A
    elif Jam<(5-JamPeriode(A)) and Jam<(720-JamBulan(A)):
        return TambahJam(A, Jam)
    elif (720-JamBulan(A))<=(5 - JamPeriode(A)):
        return MajuWaktu(ProsesAkhirBulan(A), Jam-(720-JamBulan(A)))
    else:
        return MajuWaktu(ProsesAkhirPeriode(TambahJam(A, 5-JamPeriode(A))), Jam-(5-JamPeriode(A)))

# ========================================================================================================== Main Function ( Fungsi Utama )
# Definisi dan Spesifikasi

# AccountRegist : ListAccount, string -> OperationResult
# Realisasi
def AccountRegist(L, uidAccount):
    """
    AccountRegist(L, uidAccount) mendaftarkan akun baru beridentitas uidAccount dengan paket gratis, kuota 1000, tanpa kupon dan tanpa riwayat. Ditolak jika uidAccount kosong atau sudah terdaftar di L.
    """
    if uidAccount=="":
        return MakeHasil(False, "Ditolak karena identitas Account tidak boleh kosong", L)
    elif IsRegistered(L, uidAccount):
        return MakeHasil(False, "Ditolak karena identitas Account sudah digunakan", L)
    else:
        return MakeHasil(True, "Anda Berhasil registrasi account untuk paket Gratis" , Konsi(MakeAccount(uidAccount, "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, []), L))

# PaidActivation : ListAccount, string, integer, boolean -> OperationResult
# Realisasi :
def PaidActivation(L, uidAccount, nominal, statusBayar):
    """
    PaidActivation(L, uidAccount, nominal, statusBayar) mengaktifkan paket berbayar 1 bulan (kuota 100000) jika nominal = 500000 dan statusBayar = True. Ditolak jika akun tidak ditemukan, paket berbayar masih aktif, nominal tidak tepat, atau pembayaran gagal
    """
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False, "Account tak terdaftar/tak ditemukan", L)
    elif IsPaid(FindAccount(L, uidAccount)):
        return MakeHasil(False, "Ditolak karena paket Paid masih aktif", L)
    elif nominal != 500000:
        return MakeHasil(False, "Ditolak, Nominal pembayaran harus pas Rp. 500,000", L)
    elif not statusBayar:
        return MakeHasil(False, "Ditolak, pembayaran gagal", L)
    else:
        return MakeHasil(True, "Berhasil, paket Paid sudah aktif selama 1 bulan", UpdateAccount(L, MakeAccount(uid(FindAccount(L, uidAccount)), "Paid", 100000, 0, 0, 0, KuponAktivasi(FindAccount(L, uidAccount)), TotalKuponAktivasi(FindAccount(L, uidAccount)), 0, KuponReset(FindAccount(L, uidAccount)), Log(FindAccount(L, uidAccount)))))

# PindahKeGratis : ListAccount, string -> OperationResult
# Realisasi
def PindahKeGratis(L, uidAccount):
    """
    PindahKeGratis(L, uidAccount) mengganti paket akun menjadi GRATIS tanpa pengembalian uang. Memulihkan kuota penuh, membatalkan periode berjalan, dan memutus streak periode aman tanpa menghapus kupon tersimpan. Ditolak jika akun tidak ada atau sudah berada di paket GRATIS.
    """
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False, "Account tak terdaftar/tak ditemukan", L)
    elif IsGratis(FindAccount(L, uidAccount)):
        return MakeHasil(False, "Ditolak, Akun sudah Gratis", L)
    else:
        return MakeHasil(True, "Paket berhasil diubah ke Gratis tanpa pengembalian uang", UpdateAccount(L, MakeAccount(uid(FindAccount(L, uidAccount)), "Gratis", 1000, 0, 0, 0, KuponAktivasi(FindAccount(L, uidAccount)), TotalKuponAktivasi(FindAccount(L, uidAccount)), 0, KuponReset(FindAccount(L, uidAccount)), Log(FindAccount(L, uidAccount)))))

# SendChat : ListAccount, string, string -> OperationResult
# Realisasi
def SendChat(L, uidAccount, teks):
    """
    KirimChat(L, idAkun, teks) mengirim pesan sepanjang n karakter, menghasilkan jawaban sepanjang 4n karakter, mengurangi kuota sebesar 5n karakter, dan mencatatnya ke riwayat. Ditolak jika akun tidak ada, teks kosong, atau sisa kuota < 5n.
    """ 
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False, "Account tak terdaftar/tak ditemukan", L)
    elif PanjangString(teks)==0:
        return MakeHasil(False, "Chat tak boleh kosong", L)
    elif kuota(FindAccount(L, uidAccount))<5*PanjangString(teks):
        return MakeHasil(False, "Ditolak kaerna kuota tidak mencukupi", L)
    else:
        return MakeHasil(True, "Berhasiil, Chat Terkirim", UpdateAccount(uid(FindAccount(L, uidAccount)), Paket(FindAccount(L, uidAccount)), kuota(FindAccount(L, uidAccount))-5*PanjangString(teks), JamPeriode(FindAccount(L, uidAccount)), JamBulan(FindAccount(L, uidAccount)), StreakBulanGratis(FindAccount(L, uidAccount)), KuponAktivasi(FindAccount(L, uidAccount)), TotalKuponAktivasi(FindAccount(L, uidAccount)), StreakSafePeriod(FindAccount(L, uidAccount)), KuponReset(FindAccount(L, uidAccount)), Konsi(Log(FindAccount(L, uidAccount)), MakeChat(teks, BuatJawaban(teks)))))

# CouponRedeem : ListAccount, string -> OperationResult
# Realisasi
def CouponRedeem(L,uidAccount):
    """
    RedeemKuponAktivasi(L, idAkun) menukar 1 kupon aktivasi untuk mengaktifkan paket BERBAYAR 1 bulan seharga Rp0. Ditolak jika akun tidak ditemukan, tidak sedang di paket GRATIS, atau tidak memiliki kupon aktivasi.
    """
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False, "Account tak terdaftar/tak ditemukan", L)
    elif not IsGratis(FindAccount(L, uidAccount)):
        return MakeHasil(False,"Coupon hanya bisa ditukar pada Account dengan paket Gratis", L)
    elif KuponAktivasi(FindAccount(L, uidAccount))==0:
        return MakeHasil(False, "Account tidak memiliki Kupon aktivasi", L)
    else:
        return MakeHasil(True, "Penukaran kupon aktivasi berhasil", UpdateAccount(L, MakeAccount(uid(FindAccount(L, uidAccount)), "Paid", 100000, 0, 0, 0, KuponAktivasi(FindAccount(L,uidAccount))-1, TotalKuponAktivasi(FindAccount(L, uidAccount)), 0, KuponReset(FindAccount(L, uidAccount)), Log(FindAccount(L, uidAccount)))))

# ResetCoupenRedeem : listAccount, string -> OperationResult
# Realisasi
def ResetCoupenRedeem(L, uidAccount):
    """
    RedeemKuponReset(L, idAkun) menukar 1 kupon reset (berlaku di kedua paket) untuk mengembalikan kuota penuh, membatalkan periode berjalan, dan memutus streak periode aman. Ditolak jika akun tidak ada, kupon = 0, atau kuota penuh.
    """
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False,"Account tak terdaftar/tak ditemukan", L)
    elif KuponReset(FindAccount(L, uidAccount))==0:
        return MakeHasil(False, "Account tidak memiliki Coupn Reset", L)
    elif IsKuotaPenuh(FindAccount(L, uidAccount)):
        return MakeHasil(False, "Kuota masih penuh, reset tidak diperlukan", L)
    else:
        return MakeHasil(True, "Penukaran Kupon Berhasil", UpdateAccount(L, MakeAccount(uid(FindAccount(L, uidAccount)), Paket(FindAccount(L, uidAccount)), KuotaMaks(Paket(FindAccount(L, uidAccount))), 0, JamBulan(FindAccount(L, uidAccount)), StreakBulanGratis(FindAccount(L, uidAccount)), TotalKuponAktivasi(FindAccount(L, uidAccount)), 0, KuponReset(FindAccount(L, uidAccount))-1, Log(FindAccount(L, uidAccount)))))

# FastForward : ListAccount, string, integer -> OperationResult
# Realisasi
def FastForward(L, uidAccount, Jam):
    """
    MajuWaktu(L, idAkun, jam) memajukan waktu simulasi akun sebesar 'jam' jam. Ditolak jika akun tidak ditemukan atau jam <= 0.
    """
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False,"Account tak ditemukan/tak terdaftar", L)
    elif Jam<=0:
        return MakeHasil(False, "Perpindahan jam harus lebih dari 0 jam", L)
    else:
        return MakeHasil(True, "Berhasil, Waktu simulasi Account telah dimajukan",  UpdateAccount(L, FastForward(FindAccount(L, uidAccount), Jam)))