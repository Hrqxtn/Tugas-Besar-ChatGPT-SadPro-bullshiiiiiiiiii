# nama project : Tugas besar Daspro
# Nama/NIM pembuat : kamil Suriahade, Rayyan andi, Joshua Arga, Alvaro

# ================================================ Simulasi layanan ChatGPT ====================================
# Misalkan Simulasi penggunaan periode adalah 5 jam ( standar AI zaman sekarang periodenya 5jam )
# dan simulasi penggunaan bulanan adalah 720jam (30hari x 24jam )

# ===================================================================================== Definisi Tipe
# type Chat       : <pesan:str, jawaban:str>
type Chat = tuple[str, str]
# type ChatLog    : list of Chat
type ChatLog = tuple[list[Chat]]
# type Account    : <uid:str, paket:str, kuota:int, PeriodeJam:int, JamBulan:int, StreakBulanGratis::int, KuponAktivasi:int, TotalKuponAktivasi:int, StreakSafePeriod:int, KuponReset:int, log:ChatLog>
type Account = tuple[str, str, int, int, int, int, int, int, int, int, ChatLog]
# type ListAccount   : list of Account
type ListAccount = tuple[list[Account]]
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
def FirstElmt(L: list) -> list:
    """
    FirstElmt(L) : List tidak kosong -> Element {FirstElmt(L) mengembalikan element pertama dari L.}
    """
    return L[0]

# LastElmt(L) : List tidak kosong -> Element
# Realisasi:
def LastElmt(L: list) -> list:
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
# MakeChat : Chat, Chat -> string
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

# AsnwerChat : Chat -> string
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
        { MakeAkun(...) membentuk sebuah Akun baru dengan seluruh atribut lengkapnya.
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
    Mengembalikan jenis paket ("gratis"/"Paid")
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
def KuponAcktivasi(A: Account) -> int:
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
def StreakSafePeriode(A: Account) -> int:
    """
    Mengembalikan berapa banyak jumlah periode 5 jam berturut berturut dan sisa kuota yang dimiliki, streak akan aman dan bertambah jika sisa kuota dalam periode 5 jam masih ada, dan streak akan hancur jika kuota dalam periode 5 jam habis ( tak bisa chat dengan AI lagi )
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
    MakeHasil(s, p, L) membentuk hasil operasi berisi status s, pesan p, dan ListAkun L.
    """
    return (status, pesan, data)
