# nama project : Tugas besar Daspro
# Nama/NIM pembuat : Kamil Suriahade(24060126130141), Rayyan Andi Muhammad (24060126140205), Joshua Arga(24060126140122), Muhammad Alvaro Rayne Widodo Putra(24060126140196)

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
print("\nAplikasi Konso")
print(Konso(1, [2,3,4])) # [1,2,3,4]
print(Konso(5, [])) # [5]
print(Konso("a", ["b", "c"])) # ['a', 'b', 'c']

# Konsi : Element, List -> List
# Realisasi:
def Konsi(E,L: list) -> list:
    """
    {Konsi(e, L) menghasilkan sebuah list dari e dan L dengan e sebagai elemen terakhir dari L.}
    """
    return L + [E]
print("\nAplikasi Konsi")
print(Konsi(1, [2,3,4])) # [2,3,4,1]
print(Konsi(9, [])) # [9]
print(Konsi("a", ["b", "c"])) # ['b', 'c', 'a']

# DEFINISI DAN SPESIFIKASI SELEKTOR
# Realisasi :
def FirstElmt(L: list):
    """
    FirstElmt(L) : List tidak kosong -> Element {FirstElmt(L) mengembalikan element pertama dari L.}
    """
    return L[0]
print("\nAplikasi FirstElmt")
print(FirstElmt([1,2,3,4])) # 1
print(FirstElmt(["a", "b", "c"])) # 'a'
print(FirstElmt([True, False])) # True

# LastElmt(L) : List tidak kosong -> Element
# Realisasi:
def LastElmt(L: list):
    """
    {LastElmt(L) mengembalikan element terakhir dari L.}
    """
    return L[-1]
print("\nAplikasi LastElmt")
print(LastElmt([1,2,3,4])) # 4
print(LastElmt(["a", "b", "c"])) # 'c'
print(LastElmt([True, False])) # False

# Head(L): List tidak kosong -> List
# REALISASI:
def Head(L:list)-> list :
    """
    {Head(L) mengembalikan list L tanpa elemen terakhir dari L; dapat menghasilkan list kosong.}
    """
    return L[:-1]
print("\nAplikasi Head")
print(Head([1,2,3,4])) # [1,2,3]
print(Head(["a", "b", "c"])) # ['a', 'b']
print(Head([True])) # [] 

# Tail(L): List tidak kosong -> List
# REALISASI:
def Tail(L:list) -> list :
    """
    {Tail(L) mengembalikan list L tanpa elemen pertama dari L; dapat menghasilkan list kosong.}
    """
    return L[1:]
print("\nAplikasi Tail")
print(Tail([1,2,3,4])) # [2,3,4]
print(Tail(["a", "b", "c"])) # ['b', 'c']
print(Tail([True])) # []

# DEFINISI DAN SPESIFIKASI PREDIKAT
# isEmpty(L): List -> boolean
# REALISASI:
def isEmpty(L : list)-> bool:
    """
    {isEmpty(L) bernilai True jika List merupakan list kosong.}
    """
    return L == []
print("\nAplikasi isEmpty")
print(isEmpty([])) # True
print(isEmpty([1,2,3])) # False
print(isEmpty(["a", "b"])) # False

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
print("\nAplikasi IsOneElmt")
print(IsOneElmt([])) # False
print(IsOneElmt([1])) # True
print(IsOneElmt(["a"])) # True

# DEFINISI DAN SPESIFIKASI FUNGSI LAIN
# NbElmt(L) : List -> Integer
# REALISASI:
def NbElmt(L: list) -> int:
    """
    NbElmt(L) menghasilkan banyaknya elemen dalam list.}
    """
    if isEmpty(L):
        return 0
    else:
        return 1 + NbElmt(Tail(L))
print("\nAplikasi NbElmt")
print(NbElmt([])) # 0
print(NbElmt([1,2,3])) # 3
print(NbElmt(["a", "b", "c", "d"])) # 4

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
print("\nAplikasi MakeChat")
print(MakeChat("Halo", "Hai")) # ('Halo', 'Hai')
print(MakeChat("Apa kabar?", "Baik")) # ('Apa kabar?', 'Baik')
print(MakeChat("Terima kasih", "Sama-sama")) # ('Terima kasih', 'Sama-sama')

# PesanChat: Chat -> string
# Realisasi
def PesanChat(C: Chat) -> str:
    """
    PesanChat(C) mengembalikan string pesan pengguna ke Chat C
    """
    return C[0]
print("\nAplikasi PesanChat")
print(PesanChat(MakeChat("Halo", "Hai"))) # 'Halo'
print(PesanChat(MakeChat("Apa kabar?", "Baik"))) # 'Apa kabar?'
print(PesanChat(MakeChat("Terima kasih", "Sama-sama"))) # 'Terima kasih'

# AnswerChat : Chat -> string
# Realisasi
def AnswerChat(C: Chat) -> str:
    """
    AnswerChat(C) mengembalikan string jawaban simulasi ke Chat C
    """    
    return C[1]
print("\nAplikasi AnswerChat")
print(AnswerChat(MakeChat("Halo", "Hai"))) # 'Hai'
print(AnswerChat(MakeChat("Apa kabar?", "Baik"))) # 'Baik'
print(AnswerChat(MakeChat("Terima kasih", "Sama-sama"))) # 'Sama-sama'

#------------------------------------------------------------------------------------------------------- Tipe Account
# Definisi dan Spesifikasi 

def MakeAccount(uid: str, paket: str, kuota: int, PeriodeJam: int, JamBulan: int, StreakBulanGratis: int, KuponAktivasi: int, TotalKuponAktivasi: int, StreakSafePeriod: int, KuponReset: int, Log: ChatLog) -> Account:
    """
    MakeAccount : string, string, integer, integer, integer, integer, integer, integer, integer, integer, ChatLog -> Account
        {MakeAccount(...) membentuk sebuah Akun baru dengan seluruh atribut lengkapnya.}
    """
    return (uid, paket, kuota, PeriodeJam, JamBulan, StreakBulanGratis, KuponAktivasi, TotalKuponAktivasi, StreakSafePeriod, KuponReset, Log)
print("\nAplikasi MakeAccount")
print(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, [])) # ('user1', 'Gratis', 1000, 2, 540, 2, 0, 0, 0, 3, [])
print(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, [])) # ('user2', 'Paid', 100000, 3, 220, 0, 1, 1, 0, 5, [])
print(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, [])) # ('user3', 'Gratis', 999, 1, 100, 1, 0, 0, 0, 2, [])
# uid: Account -> string
# Realisasi 
def uid(A: Account) -> str:
    """
    uid(A) Mengembalikan identitas unik account
    """
    return A[0]
print("\nAplikasi uid")
print(uid(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 'user1'
print(uid(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # 'user2'
print(uid(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # 'user3'

# Paket : Account -> string
# Realisasi
def Paket(A: Account) -> str:
    """
    Paket(A) Mengembalikan jenis paket ("Gratis"/"Paid")
    """ 
    return A[1]
print("\nAplikasi Paket")
print(Paket(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 'Gratis'
print(Paket(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # 'Paid'
print(Paket(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # 'Gratis'

# Kuota : Account -> integer
# Realisasi
def kuota(A: Account) -> int:
    """
    kuota(A) Mengembalikan sisa kuota yang dimiliki Account
    """
    return A[2]
print("\nAplikasi kuota")
print(kuota(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 1000
print(kuota(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # 100000
print(kuota(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # 999

# JamPeriode : Account -> integer
# Realisasi
def JamPeriode(A: Account) -> int:
    """
    JamPeriode(A) Mengembalikan Jam berjalan pada periode 5 jam
    """
    return A[3]
print("\nAplikasi JamPeriode")
print(JamPeriode(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 2
print(JamPeriode(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # 3
print(JamPeriode(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # 1

# JamBulan : Account -> integer
# Realisasi 
def JamBulan(A: Account) -> int:
    """
    JamBulan(A) Mengembalikan jam berjalan pada periode 720 jam dalam sebulan
    """
    return A[4]
print("\nAplikasi JamBulan")
print(JamBulan(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 540
print(JamBulan(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # 220
print(JamBulan(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # 100

# StreakBulanGratis : Account -> integer
# Realisasi
def StreakBulanGratis(A: Account) -> int:
    """
    StreakBulanGratis(A) Mengembalikan banyaknya jumlah bulan dengan paket gratis berturut turut (streak)
    """
    return A[5]
print("\nAplikasi StreakBulanGratis")
print(StreakBulanGratis(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 2
print(StreakBulanGratis(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # 0
print(StreakBulanGratis(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # 1

# KuponAktivasi : Account -> integer
# Realisasi 
def KuponAktivasi(A: Account) -> int:
    """
    KuponAktivasi(A) Mengembalikan kupon aktivasi yang tersimpan (0..1)
    """
    return A[6]
print("\nAplikasi KuponAktivasi")
print(KuponAktivasi(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 0
print(KuponAktivasi(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # 1
print(KuponAktivasi(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # 0

# TotalKuponAktivasi : Account -> integer
# Realisasi 
def TotalKuponAktivasi(A: Account) -> int:
    """
    TotalKuponAktivasi(A) Mengembalikan banyaknya kupon aktivasi yang pernah didapat (0..5)
    """
    return A[7]
print("\nAplikasi TotalKuponAktivasi")
print(TotalKuponAktivasi(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 0
print(TotalKuponAktivasi(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # 1
print(TotalKuponAktivasi(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # 0

# StreakSafePeriod : Account -> integer
# Realisasi
def StreakSafePeriod(A: Account) -> int:
    """
    StreakSafePeriod(A) Mengembalikan berapa banyak jumlah periode 5 jam berturut-turut dan sisa kuota yang dimiliki, streak akan aman dan bertambah jika sisa kuota dalam periode 5 jam masih ada, dan streak akan hancur jika kuota dalam periode 5 jam habis ( tak bisa chat dengan AI lagi )
    """
    return A[8]
print("\nAplikasi StreakSafePeriod")
print(StreakSafePeriod(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 0
print(StreakSafePeriod(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 2, 5, []))) # 2
print(StreakSafePeriod(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 4, 2, []))) # 4

# KuponReset : Account -> integer
# Realisasi
def KuponReset(A: Account) -> int:
    """
    KuponReset(A) Mengembalikan jumlah kupon reset yang dimiliki (0..5)
    """
    return A[9]
print("\nAplikasi KuponReset")
print(KuponReset(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # 3
print(KuponReset(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # 5
print(KuponReset(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # 2

# Log : Account -> ChatLog
# Realisasi 
def Log(A: Account) -> ChatLog:
    """
    Log(A) Mengembalikan riwayat chat dari akun
    """
    return A[10]
print("\nAplikasi Log")
print(Log(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, [MakeChat("Okee", "")]))) # ['Okee']
print(Log(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, [MakeChat("Hai", "HHHHaaaaiiii")]))) # [('Hai', 'HHHHaaaaiiii')]
print(Log(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # []

# --------------------------------------------------------------------------------------------------------Tipe HasilOperasi
# MakeHasil : boolean, string, ListAccount -> OperationResult
# Realisasi
def  MakeHasil(status:bool, pesan:str, data:ListAccount) -> OperationResult:
    """
    MakeHasil(s, p, L) membentuk hasil operasi berisi status s, pesan p, dan ListAccount L.
    """
    return (status, pesan, data)
print("\nAplikasi MakeHasil")
print(MakeHasil(True, "Berhasil", [])) # (True, 'Berhasil', [])
print(MakeHasil(False, "Gagal", [MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, [])])) # (False, 'Gagal', [('user1', 'Gratis', 1000, 2, 540, 2, 0, 0, 0, 3, [])])
print(MakeHasil(True, "Berhasil", [MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []), MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, [])])) # (True, 'Berhasil', [('user2', 'Paid', 100000, 3, 220, 0, 1, 1, 0, 5, []), ('user3', 'Gratis', 999, 1, 100, 1, 0, 0, 0, 2, [])])

# ------------------------------------------------------------------------------------------------------- Selektor Hasil Operasi
# Status Hasil : HasilOperasi -> Boolean
# Realisasi
def StatusHasil(H: OperationResult)-> bool:
    """
    StatusHasil(H) mengembalikan status berhasil/ditolak
    """
    return H[0]
print("\nAplikasi StatusHasil")
print(StatusHasil(MakeHasil(True, "Berhasil", []))) # True
print(StatusHasil(MakeHasil(False, "Gagal", [MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, [])]))) # False
print(StatusHasil(MakeHasil(True, "Berhasil", [MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []), MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, [])]))) # True

# PesanHasil : HasilOperasi -> string
# Realisasi 
def PesanHasil(H: OperationResult)->str:
    """
    PesanHasil(H) Mengembalikan pesan atau alasan penolakan
    """
    return H[1]
print("\nAplikasi PesanHasil")
print(PesanHasil(MakeHasil(True, "Berhasil", []))) # "Berhasil"
print(PesanHasil(MakeHasil(False, "Gagal", [MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, [])]))) # "Gagal"
print(PesanHasil(MakeHasil(True, "Berhasil", [MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []), MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, [])]))) # "Berhasil"

# DataHasil : HasilOperasi -> ListAccount
# Realisasi 
def DataHasil(H: OperationResult) -> ListAccount:
    """
    DataHasil(H) Mengembalikan keadaan ListAccount terbaru
    """
    return H[2]
print("\nAplikasi DataHasil")
print(DataHasil(MakeHasil(True, "Berhasil", []))) # []
print(DataHasil(MakeHasil(False, "Gagal", [MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, [])]))) # [('user1', 'Gratis', 1000, 2, 540, 2, 0, 0, 0, 3, [])]
print(DataHasil(MakeHasil(True, "Berhasil", [MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []), MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, [])]))) # [('user2', 'Paid', 100000, 3, 220, 0, 1, 1, 0, 5, []), ('user3', 'Gratis', 999, 1, 100, 1, 0, 0, 0, 2, [])]

# ------------------------------------------------------------------------------------------------------ Predikat
# Definisi dan Spesifikasi
# IsGratis : Account -> boolean
# Realisasi
def IsGratis(A: Account) -> bool:
    """
    IsGratis(A) bernilai True jika Account menggunakan paket gratis
    """
    return Paket(A)=="Gratis"
print("\nAplikasi IsGratis")
print(IsGratis(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # True
print(IsGratis(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # False
print(IsGratis(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # True

# IsPaid : Account -> boolean
# Realisasi
def IsPaid(A: Account) -> bool:
    """
    IsPaid(A) bernilai True jika Account menggunakan paket berbayar
    """
    return Paket(A)=="Paid"
print("\nAplikasi IsPaid")
print(IsPaid(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # False
print(IsPaid(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # True
print(IsPaid(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # False

# IsKuotaPenuh : Account -> boolean
# Realisasi
def IsKuotaPenuh(A: Account)-> bool:
    """
    IsKuotaPenuh(A) bernilai True jika sisa kuota (A) Account sama dengan kuota maksimal paketnya
    """
    return kuota(A)==KuotaMaks(Paket(A))


# IsRegistered : ListAccount, String -> boolean
# Realisasi
def IsRegistered(L: ListAccount, uidAccount: str )-> bool:
    """
    IsRegistered(L, uidAccount) bernilai True jika uidAccount sudah ada di dalam L (list)
    """
    if isEmpty(L):
        return False
    elif uid(FirstElmt(L))==uidAccount:
        return True
    else:
        return IsRegistered(Tail(L), uidAccount)
print("\nAplikasi IsRegistered")
print(IsRegistered([MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []), MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, [])], "user1")) # True
print(IsRegistered([MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []), MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, [])], "user3")) # False
print(IsRegistered([], "user1")) # False

# =============================================================================================== Fungsi Antara
# Definisi dan Spesifikasi
# KuotaMaks : string -> int
# Realisasi
def KuotaMaks(paket: str) -> int:
    """
    KuotaMaks(Paket) mengembalikan 1000 jika paket = "Gratis" dan 100000 jika Paket = "Paid"
    """
    if paket=="Gratis":
        return 1000
    else:
        return 100000
print("\nAplikasi KuotaMaks")
print(KuotaMaks("Gratis")) # 1000
print(KuotaMaks("Paid")) # 100000

print("\nAplikasi IsKuotaPenuh")
print(IsKuotaPenuh(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # True
print(IsKuotaPenuh(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []))) # True
print(IsKuotaPenuh(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # False

# CariPanjang : string, integer, integer -> integer
# Realisasi
def CariPanjang(s: str, bawah: int, atas: int) -> int:
    """
    CariPanjang(s, bawah, atas) Cari panjang s. Syarat: 0 <= bawah <= panjang s dan bawah < atas
    """
    if s[atas - 1:atas] != "":
        return CariPanjang(s, atas, atas * 2)
    if atas - bawah == 1:
        return bawah
    tengah = (bawah + atas) // 2
    if s[tengah - 1:tengah] == "":
        return CariPanjang(s, bawah, tengah)
    return CariPanjang(s, tengah, atas)
print("\nAplikasi CariPanjang")
print(CariPanjang("", 0, 1))       # 0
print(CariPanjang("Halo", 0, 1))   # 4
print(CariPanjang("abc", 2, 8))    # 3

# PanjangString : string -> integer
# Realisasi 
def PanjangString(s: str)-> int:
    """
    PanjangString(s) menghitung jumlah karakter pada string s termasuk spasi dan tanda baca
    """ 
    return CariPanjang(s, 0, 1)
print("\nAplikasi PanjangString")
print(PanjangString("Halo")) # 4
print(PanjangString("Apa kabar?")) # 10
print(PanjangString("")) # 0

# BuatJawaban : string -> string
# Realisasi
def BuatJawaban(teks: str)-> str:
    """
    BuatJawaban(teks) menghasilkan string simulasi sepanjang 4n karakter, untuk setiap 1 karakter c menghasilkan 4 karakter ( hai -> hhhhaaaaiiii )
    """
    if teks[1:] == "":
        return teks * 4
    tengah = PanjangString(teks) // 2
    return BuatJawaban(teks[:tengah]) + BuatJawaban(teks[tengah:]) 
print("\nAplikasi BuatJawaban")
print(BuatJawaban("hai")) # hhhhaaaaiiii
print(BuatJawaban("apa kabar?")) # aaaappppaaaa    kkkkaaaabbbbaaaarrrr????
print(BuatJawaban("")) # ""

# FindAccount : ListAccount, string -> Account
# Realisasi
def FindAccount(L: ListAccount, uidAccount: str) -> Account:
    """
    FindAccount(L, uidAccount) mengembalikan Account dengan identitas uidAccount dari L dengan syarat IsRegistered(L, uidAccount) = True
    """
    if uid(FirstElmt(L))==uidAccount:
        return FirstElmt(L)
    else :
        return FindAccount(Tail(L), uidAccount)
print("\nAplikasi FindAccount")
print(FindAccount([MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []), MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []), MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, [])], "user1")) # ('user1', 'Gratis', 1000, 2, 540, 2, 0, 0, 0, 3, [])
print(FindAccount([MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []), MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []), MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, [])], "user2")) # ('user2', 'Paid', 100000, 3, 220, 0, 1, 1, 0, 5, [])
print(FindAccount([MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []), MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []), MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, [])], "user3")) # ('user3', 'Gratis', 999, 1, 100, 1, 0, 0, 0, 2, [])

# UpdateAccount : ListAccount, Account -> ListAccount
# Realisasi
def UpdateAccount(L: ListAccount, NewAccount: Account) -> ListAccount:
    """
    UpdateAccount(L, NewAccount) menghasilkan ListAccount baru dengan mengganti elemen uid yang sama dengan uid(NewAccount) tanpa mengubah List lama
    """
    if isEmpty(L):
        return []
    elif uid(FirstElmt(L))==uid(NewAccount):
        return Konso(NewAccount, Tail(L))
    else:
        return Konso(FirstElmt(L), UpdateAccount(Tail(L), NewAccount))
print("\nAplikasi UpdateAccount")
print(UpdateAccount([MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []), MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, [])], MakeAccount("user1", "Paid", 50000, 1, 100, 1, 0, 0, 0, 2, []))) # [('user1', 'Paid', 50000, 1, 100, 1, 0, 0, 0, 2, []), ('user2', 'Paid', 100000, 3, 220, 0, 1, 1, 0, 5, [])]
print(UpdateAccount([MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []), MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, [])], MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # [('user1', 'Gratis', 1000, 2, 540, 2, 0, 0, 0, 3, []), ('user2', 'Paid', 100000, 3, 220, 0, 1, 1, 0, 5, [])]
print(UpdateAccount([], MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []))) # []

# ProsesAkhirPeriode : Account -> Account 
# Realisasi
def ProsesAkhirPeriode(A: Account) -> Account:
    """
    ProsesAkhirPeriode(A) memproses selesainya satu periode 5 jam: mengecek sisa kuota untuk streak periode aman & bonus kupon reset (maks 5 tersimpan), memulihkan kuota penuh, dan mereset PeriodeJam menjadi 0
    """
    if kuota(A)>0 and StreakSafePeriod(A)+1==5 and KuponReset(A)<5:
        return MakeAccount(uid(A), Paket(A), KuotaMaks(Paket(A)), 0, JamBulan(A), StreakBulanGratis(A), KuponAktivasi(A), TotalKuponAktivasi(A), 0, KuponReset(A)+1, Log(A))
    elif kuota(A)>0 and StreakSafePeriod(A)+1<5:
        return MakeAccount(uid(A), Paket(A), KuotaMaks(Paket(A)), 0, JamBulan(A), StreakBulanGratis(A), KuponAktivasi(A), TotalKuponAktivasi(A), StreakSafePeriod(A)+1, KuponReset(A), Log(A))
    else:
        return MakeAccount(uid(A), Paket(A), KuotaMaks(Paket(A)), 0, JamBulan(A), StreakBulanGratis(A), KuponAktivasi(A), TotalKuponAktivasi(A), 0, KuponReset(A), Log(A))
print("\nAplikasi ProsesAkhirPeriode")
print(ProsesAkhirPeriode(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 4, 3, []))) # ('user1', 'Gratis', 1000, 0, 540, 2, 0, 0, 0, 4, [])
print(ProsesAkhirPeriode(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 2, 5, []))) # ('user2', 'Paid', 100000, 0, 220, 0, 1, 1, 3, 5, [])
print(ProsesAkhirPeriode(MakeAccount("user3", "Gratis", 0, 1, 100, 1, 0, 0, 0, 2, []))) # ('user3', 'Gratis', 1000, 0, 100, 1, 0, 0, 0, 2, [])

# ProsesAkhirBulan : Account -> Account
# Realisasi
def ProsesAkhirBulan(A: Account) -> Account:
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
print("\nAplikasi ProsesAkhirBulan")
print(ProsesAkhirBulan(MakeAccount("user1", "Gratis", 1000, 2, 540, 4, 0, 4, 4, 3, []))) # ('user1', 'Gratis', 1000, 0, 0, 0, 1, 5, 0, 3, [])
print(ProsesAkhirBulan(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 2, 5, []))) # ('user2', 'Gratis', 1000, 0, 0, 0, 1, 1, 0, 5, [])
print(ProsesAkhirBulan(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []))) # ('user3', 'Gratis', 1000, 0, 0, 2, 0, 0, 0, 2, [])

# TambahJam : Account, integer >= 0 -> Account
# Realisasi
def TambahJam(A: Account, j: int) -> Account:
    """
    TambahJam(A, j) menghasilkan Akun baru dengan nilai JamPeriode dan JamBulan masing-masing bertambah sebesar j jam, tanpa mengubah atribut akun lainnya.
    Prasyarat: j >= 0, JamPeriode(A) + j <= 5, dan JamBulan(A) + j <= 720.
    """
    return MakeAccount(uid(A), Paket(A), kuota(A), JamPeriode(A)+j, JamBulan(A)+j, StreakBulanGratis(A), KuponAktivasi(A), TotalKuponAktivasi(A), StreakSafePeriod(A), KuponReset(A), Log(A))
print("\nAplikasi TambahJam")
print(TambahJam(MakeAccount("user1", "Gratis", 1000, 2, 540, 2, 0, 0, 0, 3, []), 2)) # ('user1', 'Gratis', 1000, 4, 542, 2, 0, 0, 0, 3, [])
print(TambahJam(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []), 1)) # ('user2', 'Paid', 100000, 4, 221, 0, 1, 1, 0, 5, [])
print(TambahJam(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []), 3)) # ('user3', 'Gratis', 999, 4, 103, 1, 0, 0, 0, 2, [])

# MajuWaktu : Account, int -> Account
# Realisasi 
def MajuWaktu(A: Account, Jam: int) -> Account:
    """
    MajuWaktu(A, Jam) memajukan waktu simulasi akun A sebesar 'Jam' secara rekursif dengan melompat ke batas kejadian terdekat (akhir periode 5 jam atau akhir bulan 720 jam). Prasyarat: Jam >= 0.
    """
    if Jam == 0:
        return A
    elif Jam > 720:
        paruh = Jam // 2
        return MajuWaktu(MajuWaktu(A, paruh), Jam - paruh)

    sisaPeriode = 5 - JamPeriode(A)
    sisaBulan = 720 - JamBulan(A)
    if Jam < sisaPeriode and Jam < sisaBulan:
        return TambahJam(A, Jam)
    elif sisaBulan == sisaPeriode:
        return MajuWaktu(ProsesAkhirBulan(ProsesAkhirPeriode(TambahJam(A, sisaPeriode))), Jam - sisaBulan)
    
    elif sisaBulan < sisaPeriode:
        return MajuWaktu(ProsesAkhirBulan(A), Jam - sisaBulan)
    else:
        return MajuWaktu(ProsesAkhirPeriode(TambahJam(A, sisaPeriode)), Jam - sisaPeriode)
print("\nAplikasi MajuWaktu")
print(MajuWaktu(MakeAccount("user1", "Gratis", 1000, 4, 719, 0, 0, 0, 4, 4, []), 1)) # ('user1', 'Gratis', 1000, 0, 0, 1, 0, 0, 0, 5, [])
print(MajuWaktu(MakeAccount("user2", "Paid", 100000, 3, 220, 0, 1, 1, 0, 5, []), 3)) # ('user2', 'Paid', 100000, 1, 223, 0, 1, 1, 1, 5, [])
print(MajuWaktu(MakeAccount("user3", "Gratis", 999, 1, 100, 1, 0, 0, 0, 2, []), 10)) # ('user3', 'Gratis', 1000, 1, 110, 1, 0, 0, 2, 2, [])

# ========================================================================================================== Main Function ( Fungsi Utama )
# Definisi dan Spesifikasi
# AccountRegist : ListAccount, string -> OperationResult
# Realisasi
def AccountRegist(L: ListAccount, uidAccount: str) -> OperationResult:
    """
    AccountRegist(L, uidAccount) mendaftarkan akun baru beridentitas uidAccount dengan paket gratis, kuota 1000, tanpa kupon dan tanpa riwayat. Ditolak jika uidAccount kosong atau sudah terdaftar di L.
    """
    if uidAccount=="":
        return MakeHasil(False, "Ditolak karena identitas Account tidak boleh kosong", L)
    elif IsRegistered(L, uidAccount):
        return MakeHasil(False, "Ditolak karena identitas Account sudah digunakan", L)
    else:
        return MakeHasil(True, "Anda Berhasil registrasi account untuk paket Gratis" , Konsi(MakeAccount(uidAccount, "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, []), L))
print("\nAplikasi AccountRegist")
print(AccountRegist([], "user1")) # (True, 'Anda Berhasil registrasi account untuk paket Gratis', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])
print(AccountRegist([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1")) # (False, 'Ditolak karena identitas Account sudah digunakan', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])
print(AccountRegist([], "")) # (False, 'Ditolak karena identitas Account tidak boleh kosong', [])

# PaidActivation : ListAccount, string, integer, boolean -> OperationResult
# Realisasi :
def PaidActivation(L:ListAccount, uidAccount: str , nominal: int, statusBayar: bool) -> OperationResult:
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
print("\nAplikasi PaidActivation")
print(PaidActivation([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1", 500000, True)) # (True, 'Berhasil, paket Paid sudah aktif selama 1 bulan', [('user1', 'Paid', 100000, 0, 0, 0, 0, 0, 0, 0, [])])
print(PaidActivation([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1", 400000, True)) # (False, 'Ditolak, Nominal pembayaran harus pas Rp. 500,000', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])
print(PaidActivation([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1", 500000, False)) # (False, 'Ditolak, pembayaran gagal', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])

# PindahKeGratis : ListAccount, string -> OperationResult
# Realisasi
def PindahKeGratis(L: ListAccount, uidAccount: str) -> OperationResult:
    """
    PindahKeGratis(L, uidAccount) mengganti paket akun menjadi GRATIS tanpa pengembalian uang. Memulihkan kuota penuh, membatalkan periode berjalan, dan memutus streak periode aman tanpa menghapus kupon tersimpan. Ditolak jika akun tidak ada atau sudah berada di paket GRATIS.
    """
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False, "Account tak terdaftar/tak ditemukan", L)
    elif IsGratis(FindAccount(L, uidAccount)):
        return MakeHasil(False, "Ditolak, Akun sudah Gratis", L)
    else:
        return MakeHasil(True, "Paket berhasil diubah ke Gratis tanpa pengembalian uang", UpdateAccount(L, MakeAccount(uid(FindAccount(L, uidAccount)), "Gratis", 1000, 0, 0, 0, KuponAktivasi(FindAccount(L, uidAccount)), TotalKuponAktivasi(FindAccount(L, uidAccount)), 0, KuponReset(FindAccount(L, uidAccount)), Log(FindAccount(L, uidAccount)))))
print("\nAplikasi PindahKeGratis")
print(PindahKeGratis([MakeAccount("user1", "Paid", 100000, 0, 0, 0, 0, 0, 0, 0, [])], "user1")) # (True, 'Paket berhasil diubah ke Gratis tanpa pengembalian uang', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])
print(PindahKeGratis([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1")) # (False, 'Ditolak, Akun sudah Gratis', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])
print(PindahKeGratis([MakeAccount("user1", "Paid", 100000, 0, 0, 0, 0, 0, 0, 0, [])], "user2")) # (False, 'Account tak terdaftar/tak ditemukan', [('user1', 'Paid', 100000, 0, 0, 0, 0, 0, 0, 0, [])])

# SendChat : ListAccount, string, string -> OperationResult
# Realisasi
def SendChat(L: ListAccount, uidAccount: str, teks: str) -> OperationResult:
    """
    SendChat(L, uidAccount, teks) mengirim pesan sepanjang n karakter, menghasilkan jawaban sepanjang 4n karakter, mengurangi kuota sebesar 5n karakter, dan mencatatnya ke riwayat. Ditolak jika akun tidak ada, teks kosong, atau sisa kuota < 5n.
    """ 
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False, "Account tak terdaftar/tak ditemukan", L)
    elif PanjangString(teks)==0:
        return MakeHasil(False, "Chat tak boleh kosong", L)
    elif kuota(FindAccount(L, uidAccount))<5*PanjangString(teks):
        return MakeHasil(False, "Ditolak karena kuota tidak mencukupi", L)
    else:
        A = FindAccount(L, uidAccount)
        return MakeHasil(True, "Berhasil, Chat Terkirim", UpdateAccount(L, MakeAccount(
        uid(A), Paket(A), kuota(A) - 5*PanjangString(teks), JamPeriode(A), JamBulan(A),
        StreakBulanGratis(A), KuponAktivasi(A), TotalKuponAktivasi(A),
        StreakSafePeriod(A), KuponReset(A), Konsi(MakeChat(teks, BuatJawaban(teks)), Log(A)),
        )))
print("\nAplikasi SendChat")
print(SendChat([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1", "Halo")) # (True, 'Berhasil, Chat Terkirim', [('user1', 'Gratis', 980, 0, 0, 0, 0, 0, 0, 0, [('Halo', 'HHHHaaaalllloooo')])])
print(SendChat([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1", "")) # (False, 'Chat tak boleh kosong', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])
print(SendChat([MakeAccount("user1", "Gratis", 10, 0, 0, 0, 0, 0, 0, 0, [])], "user1", "Halo")) # (False, 'Ditolak karena kuota tidak mencukupi', [('user1', 'Gratis', 10, 0, 0, 0, 0, 0, 0, 0, [])])

# CouponRedeem : ListAccount, string -> OperationResult
# Realisasi
def CouponRedeem(L: ListAccount, uidAccount: str) -> OperationResult:
    """
    CouponRedeem(L, idAkun) menukar 1 kupon aktivasi untuk mengaktifkan paket BERBAYAR 1 bulan seharga Rp0. Ditolak jika akun tidak ditemukan, tidak sedang di paket GRATIS, atau tidak memiliki kupon aktivasi.
    """
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False, "Account tak terdaftar/tak ditemukan", L)
    elif not IsGratis(FindAccount(L, uidAccount)):
        return MakeHasil(False,"Coupon hanya bisa ditukar pada Account dengan paket Gratis", L)
    elif KuponAktivasi(FindAccount(L, uidAccount))==0:
        return MakeHasil(False, "Account tidak memiliki Kupon aktivasi", L)
    else:
        return MakeHasil(True, "Penukaran kupon aktivasi berhasil", UpdateAccount(L, MakeAccount(uid(FindAccount(L, uidAccount)), "Paid", 100000, 0, 0, 0, KuponAktivasi(FindAccount(L,uidAccount))-1, TotalKuponAktivasi(FindAccount(L, uidAccount)), 0, KuponReset(FindAccount(L, uidAccount)), Log(FindAccount(L, uidAccount)))))
print("\nAplikasi CouponRedeem")
print(CouponRedeem([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 1, 0, 0, 0, [])], "user1")) # (True, 'Penukaran kupon aktivasi berhasil', [('user1', 'Paid', 100000, 0, 0, 0, 0, 0, 0, 0, [])])
print(CouponRedeem([MakeAccount("user1", "Paid", 100000, 0, 0, 0, 1, 0, 0, 0, [])], "user1")) # (False, 'Coupon hanya bisa ditukar pada Account dengan paket Gratis', [('user1', 'Paid', 100000, 0, 0, 0, 1, 0, 0, 0, [])])
print(CouponRedeem([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1")) # (False, 'Account tidak memiliki Kupon aktivasi', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])

# ResetCouponRedeem : listAccount, string -> OperationResult
# Realisasi
def ResetCouponRedeem(L: ListAccount, uidAccount: str) -> OperationResult:
    """
    ResetCouponRedeem(L, idAkun) menukar 1 kupon reset (berlaku di kedua paket) untuk mengembalikan kuota penuh, membatalkan periode berjalan, dan memutus streak periode aman. Ditolak jika akun tidak ada, kupon = 0, atau kuota penuh.
    """
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False,"Account tak terdaftar/tak ditemukan", L)
    elif KuponReset(FindAccount(L, uidAccount))==0:
        return MakeHasil(False, "Account tidak memiliki Kupon Reset", L)
    elif IsKuotaPenuh(FindAccount(L, uidAccount)):
        return MakeHasil(False, "Kuota masih penuh, reset tidak diperlukan", L)
    else:
        return MakeHasil(True, "Penukaran Kupon Berhasil", UpdateAccount(L, MakeAccount(uid(FindAccount(L, uidAccount)), Paket(FindAccount(L, uidAccount)), KuotaMaks(Paket(FindAccount(L, uidAccount))), 0, JamBulan(FindAccount(L, uidAccount)), StreakBulanGratis(FindAccount(L, uidAccount)), KuponAktivasi(FindAccount(L, uidAccount)), TotalKuponAktivasi(FindAccount(L, uidAccount)), 0, KuponReset(FindAccount(L, uidAccount))-1, Log(FindAccount(L, uidAccount)))))
print("\nAplikasi ResetCouponRedeem")
print(ResetCouponRedeem([MakeAccount("user1", "Gratis", 500, 0, 0, 0, 0, 0, 0, 1, [])], "user1")) # (True, 'Penukaran Kupon Berhasil', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])
print(ResetCouponRedeem([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 1, [])], "user1")) # (False, 'Kuota masih penuh, reset tidak diperlukan', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 1, [])])
print(ResetCouponRedeem([MakeAccount("user1", "Gratis", 500, 0, 0, 0, 0, 0, 0, 0, [])], "user1")) # (False, 'Account tidak memiliki Kupon Reset', [('user1', 'Gratis', 500, 0, 0, 0, 0, 0, 0, 0, [])])

# FastForward : ListAccount, string, integer -> OperationResult
# Realisasi
def FastForward(L:ListAccount, uidAccount:str, Jam:int) -> OperationResult:
    """
    FastForward(L, uidAccount, jam) memajukan waktu simulasi akun sebesar 'jam' jam. Ditolak jika akun tidak ditemukan atau jam <= 0.
    """
    if not IsRegistered(L, uidAccount):
        return MakeHasil(False,"Account tak ditemukan/tak terdaftar", L)
    elif Jam<=0:
        return MakeHasil(False, "Perpindahan jam harus lebih dari 0 jam", L)
    else:
        return MakeHasil(True, "Berhasil, Waktu simulasi Account telah dimajukan",  UpdateAccount(L, MajuWaktu(FindAccount(L, uidAccount), Jam)))
print("\nAplikasi FastForward")
print(FastForward([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1", 10)) # (True, 'Berhasil, Waktu simulasi Account telah dimajukan', [('user1', 'Gratis', 1000, 0, 10, 0, 0, 0, 2, 0, [])])
print(FastForward([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user1", -5)) # (False, 'Perpindahan jam harus lebih dari 0 jam', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])
print(FastForward([MakeAccount("user1", "Gratis", 1000, 0, 0, 0, 0, 0, 0, 0, [])], "user2", 5)) # (False, 'Account tak ditemukan/tak terdaftar', [('user1', 'Gratis', 1000, 0, 0, 0, 0, 0, 0, 0, [])])
