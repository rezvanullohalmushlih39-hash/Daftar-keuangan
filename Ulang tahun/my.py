import pygame
import sys

# --- 1. INISIALISASI PYGAME ---
pygame.init()

# --- 2. KONFIGURASI JENDELA GAME ---
LEBAR = 800
TINGGI = 600
JUDUL = "Pong Sederhana Python"
FPS = 60

# Warna
PUTIH = (255, 255, 255)
HITAM = (0, 0, 0)

# Inisialisasi jendela
layar = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption(JUDUL)
clock = pygame.time.Clock()

# --- 3. OBJEK GAME ---

# Bola
bola_lebar = 20
bola_tinggi = 20
bola = pygame.Rect(LEBAR // 2 - bola_lebar // 2, TINGGI // 2 - bola_tinggi // 2, bola_lebar, bola_tinggi)
kecepatan_bola_x = 5 * pygame.choice((1, -1)) # Kecepatan awal acak ke kiri/kanan
kecepatan_bola_y = 5 * pygame.choice((1, -1))

# Pemain (Paddle Kiri)
pemain_lebar = 10
pemain_tinggi = 100
pemain = pygame.Rect(50, TINGGI // 2 - pemain_tinggi // 2, pemain_lebar, pemain_tinggi)
kecepatan_pemain = 7

# Komputer (Paddle Kanan)
komputer = pygame.Rect(LEBAR - 50 - pemain_lebar, TINGGI // 2 - pemain_tinggi // 2, pemain_lebar, pemain_tinggi)
kecepatan_komputer = 6

# Skor
skor_pemain = 0
skor_komputer = 0
font = pygame.font.Font(None, 74)

# --- 4. FUNGSI LOGIKA GAME ---

def gerakan_bola():
    """Menggerakkan bola dan mengecek tabrakan dinding."""
    global bola, kecepatan_bola_x, kecepatan_bola_y, skor_pemain, skor_komputer
    
    # 1. Gerakkan
    bola.x += kecepatan_bola_x
    bola.y += kecepatan_bola_y

    # 2. Tabrakan Dinding Atas/Bawah
    if bola.top <= 0 or bola.bottom >= TINGGI:
        kecepatan_bola_y *= -1 # Balik arah Y

    # 3. Mencetak Skor (Dinding Kiri/Kanan)
    if bola.left <= 0:
        skor_komputer += 1
        reset_bola()
    elif bola.right >= LEBAR:
        skor_pemain += 1
        reset_bola()

def reset_bola():
    """Mengatur ulang posisi bola ke tengah dan mengacak arah awal."""
    global bola, kecepatan_bola_x, kecepatan_bola_y
    bola.x = LEBAR // 2 - bola_lebar // 2
    bola.y = TINGGI // 2 - bola_tinggi // 2
    
    # Kecepatan tetap, tapi arah X diacak
    kecepatan_y = abs(kecepatan_bola_y)
    kecepatan_x = abs(kecepatan_bola_x)
    kecepatan_bola_y = kecepatan_y * pygame.choice((1, -1))
    kecepatan_bola_x = kecepatan_x * pygame.choice((1, -1))

def gerakan_komputer():
    """Menggerakkan paddle komputer (AI sederhana)."""
    # Jika bola di atas paddle komputer, paddle bergerak ke atas
    if komputer.top < bola.y and komputer.bottom < TINGGI:
        komputer.y += kecepatan_komputer
    # Jika bola di bawah paddle komputer, paddle bergerak ke bawah
    elif komputer.bottom > bola.y and komputer.top > 0:
        komputer.y -= kecepatan_komputer

    # Batasi gerakan agar tidak keluar batas
    if komputer.top <= 0:
        komputer.top = 0
    if komputer.bottom >= TINGGI:
        komputer.bottom = TINGGI

def cek_tabrakan():
    """Mengecek tabrakan antara bola dan kedua paddle."""
    global kecepatan_bola_x, kecepatan_bola_y

    # Tabrakan dengan Pemain (Kiri)
    if bola.colliderect(pemain):
        kecepatan_bola_x *= -1.05 # Balik arah dan sedikit percepat
    
    # Tabrakan dengan Komputer (Kanan)
    if bola.colliderect(komputer):
        kecepatan_bola_x *= -1.05 # Balik arah dan sedikit percepat


# --- 5. GAME LOOP UTAMA ---
running = True
while running:
    
    # --- A. PENANGANAN INPUT (EVENT) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # Gerakan Pemain (Keyboard)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                pemain.y -= kecepatan_pemain * 2 # Menggandakan kecepatan saat ditekan
            if event.key == pygame.K_DOWN:
                pemain.y += kecepatan_pemain * 2
        
        # Menghentikan gerakan saat tombol dilepas (opsional)
        # if event.type == pygame.KEYUP:
        #     pass

    # Batasi gerakan pemain agar tidak keluar batas
    if pemain.top <= 0:
        pemain.top = 0
    if pemain.bottom >= TINGGI:
        pemain.bottom = TINGGI

    # --- B. UPDATE LOGIKA GAME ---
    gerakan_bola()
    gerakan_komputer()
    cek_tabrakan()

    # --- C. GAMBAR (RENDERING) ---
    
    # 1. Latar Belakang
    layar.fill(HITAM)

    # 2. Gambar Objek
    pygame.draw.rect(layar, PUTIH, pemain)     # Paddle Pemain
    pygame.draw.rect(layar, PUTIH, komputer)   # Paddle Komputer
    pygame.draw.ellipse(layar, PUTIH, bola)    # Bola
    
    # 3. Garis Tengah
    pygame.draw.aaline(layar, PUTIH, (LEBAR // 2, 0), (LEBAR // 2, TINGGI))

    # 4. Tampilkan Skor
    skor_pemain_text = font.render(str(skor_pemain), True, PUTIH)
    layar.blit(skor_pemain_text, (LEBAR // 4, 20))
    
    skor_komputer_text = font.render(str(skor_komputer), True, PUTIH)
    layar.blit(skor_komputer_text, (LEBAR * 3 // 4 - 30, 20)) # Sesuaikan posisi

    # 5. Refresh Layar
    pygame.display.flip()
    
    # Batasi FPS
    clock.tick(FPS)

# --- 6. KELUAR DARI PYGAME ---
pygame.quit()
sys.exit()