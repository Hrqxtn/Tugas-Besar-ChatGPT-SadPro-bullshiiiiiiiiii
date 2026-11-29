# nama project : Tugas besar Daspro
# Nama/NIM pembuat : kamil Suriahade, Rayyan andi, Joshua Arga, Alvaro

# ================================================ Simulasi layanan ChatGPT ====================================
# Misalkan Simulasi penggunaan periode adalah 5 jam ( standar AI zaman sekarang periodenya 5jam )
# dan simulasi penggunaan bulanan adalah 720jam (30hari x 24jam )

# ===================================================================================== Definisi Tipe
# type Chat       : <pesan:str, jawaban:str>
# type ChatLog    : list of Chat
# type Account    : <uid:str, paket:str, kuota:int, PeriodeJam:int, JamBulan:int, StreakBulanGratis::int, KuponAktivasi:int, TotalKuponAktivasi:int, StreakSafePeriod:int, KuponReset:int, log:ChatLog>
# type ListAkun   : list of Account
# type OperationResult:<status:bool, pesan:str, data:ListAkun>

# ======================================================================================= Primitif List dasar
# Definisi dan spesifikasi
# Konso : Element, List -> List
"""
{Konso(e, L) menghasilkan sebuah list dari e dan L dengan e sebagai elemen pertama dari L.}
"""
# Realisasi :
def Konso(E,L: list) -> list:
    return [E] + L

# Konsi : Element, List -> List
"""
{Konsi(e, L) menghasilkan sebuah list dari e dan L dengan e sebagai elemen terakhir dari L.}
"""
# Realisasi:
def Konsi(E,L: list) -> list:
    return L + [E]

# Definisi dan Spesifikasi Selektor
"""
FirstElmt(L) : List tidak kosong -> Element {FirstElmt(L) mengembalikan element pertama dari L.}
"""
# Realisasi :
def FirstElmt(L: list) -> list:
    return L[0]

# LastElmt(L) : List tidak kosong -> Element
"""
{LastElmt(L) mengembalikan element terakhir dari L.}
"""
# Realisasi:
def LastElmt(L: list) -> list:
    return L[-1]

# Head(L): List tidak kosong -> List
"""
{Head(L) mengembalikan list L tanpa elemen terakhir dari L; dapat menghasilkan list kosong.}
"""
# REALISASI:
def Head(L:list)-> list :
    return L[:-1]

# Tail(L): List tidak kosong -> List
"""
{Tail(L) mengembalika list L tanpa elemen pertama dari L; dapat menghasilkan list kosong.}
"""
# REALISASI:
def Tail(L:list) -> list :
    return L[1:]

# isEmpty(L): List -> boolean
"""
{isEmpty(L) bernilai True jika List merupakan list kosong.}
"""
# REALISASI:
def isEmpty(L : list)-> bool:
    return L == []

# IsOneElmt(L): List -> boolean
"""
{IsOneElmt(L) bernilai True jika List hanya memiliki tepat satu elemen.}
"""
# REALISASI:
def IsOneElmt(L: list) -> bool:
    if isEmpty(L):
        return False
    else:
        return Tail(L)==[] and Head(L)==[]


# NbElmt(L): List -> integer
"""
{NbElmt(L) menghasilkan banyaknya elemen dalam list L.}
"""
# REALISASI:
def NbElmt(L: list)-> int:
    if isEmpty(L):
        return 0
    else:
        return 1 + NbElmt(Tail(L))

# Definisi dan Spesifikasi fungsi yang mengoperasikan list
# NbElmt(L) : List -> Integer
"""
Elmt(L) menghasilkan banyaknya elemen dalam list.}
"""
# Realisasi 

def NbElmt(L: list) -> int:
    if IsEmpty(L):
        return 0
    else:
        return 1 + NbElmt(Tail(L))

#===================================================================================== Konstruktor, Selektor dan Tipe bentukan
# ----------------------------------------------------------------------------------------------------- Tipe Chat
# Definisi dan Spesifikasi
# MakeChat : Chat,Chat -> string
"""
MakeChat(pesan, jawaban) membentuk satu entri ke ChatLog/Riwayat Chat
"""
# Realisasi
def MakeChat(pesan:str, jawaban:str)-> str;
    return [pesan, jawaban]

# PesanChat: Chat -> string
"""
PesanChat(C) mengembalikan string pesan pengguna ke Chat C
"""
# Realisasi
def PesanChat(C):
    return C[0]

# AsnwerChat : Chat -> string
"""
AnswerChat(C) mengembalikan string jawaban simulasi ke Chat C
"""
# Realisasi
def AnswerChat(C):
    return C[1]

#------------------------------------------------------------------------------------------------------- Tipe Account
# Definisi dan Spesifikasi 
"""
MakeAccount : string, string, integer, integer, integer, integer, integer, integer, integer, integer, RiwayatChat -> Account
    { MakeAkun(...) membentuk sebuah Akun baru dengan seluruh atribut lengkapnya.
"""
# Realisasi
def MakeAccount(uid, paket, kuota, PeriodeJam, JamBulan, StreakBulanGratis, KuponAktivasi, TotalKuponAktivasi, StreakSafePeriod, KuponReset, Log)
    return [uid, paket, kuota, PeriodeJam, JamBulan, StreakBulanGratis, KuponAktivasi, TotalKuponAktivasi, StreakSafePeriod, KuponReset, Log]

# Definisi dan Spesifikasi Selektor Account :
# uid: Account -> string
"""
Mengembalikan identitas unik account
"""
# Realisasi 
def uid(A):
    return A[0]

# Paket : Account -> string
"""
Mengembalikan jenis paket ("gratis"/"Paid")
"""
# Realisasi
def Paket(A):
    return A[1]

# kuota : Account -> int
"""
Mengembalikan sisa kuota yang dimiliki Account
"""
# Realisasi
def kuota(A):
    return A[2]

# JamPeriode : Account -> int
"""
Mengembalikan Jam berjalan pada periode 5 jam
"""
# Realisasi
def JamPeriode(A):
    return A[3]

# JamBulan : Account -> int
"""
Mengembalikan jam berjalan pada periode 720 jam dalam sebulan
"""
# Realisasi 
def JamBulan(A):
    return A[4]

# StreakBulanGratis : Account -> int
"""
Mengembalikan banyaknya jumlah bulan dengan paket gratis berturut turut (streak)
"""
# Realisasi
def StreakBulanGratis(A):
    return A[5]

# KuponAktivasi : Account -> int
"""
Mengembalikan kupon aktivasi yang tersimpan (0..1)
"""
# Realisasi 
def KuponAcktivasi(A);
    return A[6]

# TotalKuponAktivasi : Account -> int
"""
Mengembalikan banyaknya kupon aktivasi yang pernah didapat (0..5)
"""
# Realisasi 
def TotalKuponAktivasi(A);
    return A[7]

# StreakSafePeriod : Account -> int
"""
Mengembalikan berapa banyak jumlah periode 5 jam berturut berturut dan sisa kuota yang dimiliki, streak akan aman dan bertambah jika sisa kuota dalam periode 5 jam masih ada, dan streak akan hancur jika kuota dalam periode 5 jam habis ( tak bisa chat dengan AI lagi )
"""
# Realisasi
def StreakSafePeriode(A):
    return A[8]

# KuponReset : Account -> int
"""
Mengembalikan jumlah kupon reset yang dimiliki (0..5)
"""
# Realisasi
def KuponReset(A):
    return A[9]

# Log : Account -> ChatLog
"""
Mengembalikan riwayat chat dari akun
"""
# Realisasi 
def Log(A):
    return A[10]

# --------------------------------------------------------------------------------------------------------Tipe HasilOperasi
# MakeHasil : boolean, string, ListAccount -> HasilOperasi
"""
MakeHasil(s, p, L) membentuk hasil operasi berisi status s, pesan p, dan ListAkun L.
"""
# Realisasi
def  MakeHasil(status:bool, pesan:str, data:ListAccount) -> HasilOperasi:
    return [status, pesan, data]