import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap
from typing import List, Tuple, Generator

class AnimatedFilling:
    """
    Kelas untuk mengimplementasikan dan memvisualisasikan algoritma 
    Area Filling secara Iteratif (4-connected).
    """

    @staticmethod
    def generate_test_grids(size: int = 64) -> Tuple[np.ndarray, np.ndarray, Tuple[int, int]]:
        """
        Membuat dua jenis grid untuk pengetesan dengan topologi kompleks (berlubang):
        1. grid_f (Flood Fill): Area solid dengan rintangan di tengah.
        2. grid_b (Boundary Fill): Garis tepi luar dan garis rintangan dalam.
        """
        grid_b = np.zeros((size, size), dtype=int)
        grid_f = np.zeros((size, size), dtype=int)
        Y, X = np.ogrid[:size, :size]
        
        # 1. Buat bentuk dasar luar (Blobs)
        blobs = [
            (25, 20, 12), (35, 18, 14), (50, 25, 12), 
            (25, 38, 14), (40, 42, 16), (32, 50, 12)
        ]
        outer_mask = np.zeros((size, size), dtype=bool)
        for cx, cy, r in blobs:
            outer_mask |= ((X - cx)**2 + (Y - cy)**2 <= r**2)
            
        # 2. Buat rintangan dalam (Holes/Batas Dalam)
        holes = [
            (35, 30, 5),   # Lubang lingkaran di tengah
            (45, 38, 4)    # Lubang lingkaran kedua
        ]
        inner_mask = np.zeros((size, size), dtype=bool)
        for cx, cy, r in holes:
            inner_mask |= ((X - cx)**2 + (Y - cy)**2 <= r**2)
            
        # Area target utama adalah area luar dikurangi rintangan dalam
        fillable_mask = outer_mask & ~inner_mask
        
        # 3. Ekstrak Boundary (Tepi) menggunakan erosi morfologi matriks
        # Teknik ini otomatis membuat tepi untuk batas luar DAN batas rintangan dalam
        padded_mask = np.pad(fillable_mask, 1, mode='constant', constant_values=False)
        eroded_mask = (padded_mask[1:-1, 1:-1] & 
                       padded_mask[0:-2, 1:-1] & padded_mask[2:, 1:-1] & 
                       padded_mask[1:-1, 0:-2] & padded_mask[1:-1, 2:])
        boundary_mask = fillable_mask & ~eroded_mask
        
        # Set Grid Boundary-Fill (1 = Boundary Color)
        grid_b[boundary_mask] = 1
        
        # Set Grid Flood-Fill (3 = Old Color, 1 = Rintangan)
        grid_f[fillable_mask] = 3
        grid_f[inner_mask] = 1 # Warnai rintangan agar terlihat jelas
        
        # Titik benih ditempatkan di sisi kiri atas, aman dari rintangan
        seed_point = (25, 20)
        
        return grid_f, grid_b, seed_point

    @staticmethod
    def flood_fill_generator(image: np.ndarray, x: int, y: int, 
                             fill_color: int, old_color: int, 
                             yield_step: int = 15) -> Generator[np.ndarray, None, None]:
        img = image.copy()
        rows, cols = img.shape
        if yield_step <= 0:
            raise ValueError("yield_step harus positif")
        if not (0 <= x < rows and 0 <= y < cols):
            yield img
            return
        if img[x, y] != old_color or img[x, y] == fill_color:
            yield img
            return

        stack = [(x, y)]
        filled_count = 0
        
        while stack:
            cx, cy = stack.pop()
            if 0 <= cx < rows and 0 <= cy < cols:
                if img[cx, cy] == old_color:
                    img[cx, cy] = fill_color
                    filled_count += 1
                    
                    stack.append((cx + 1, cy))
                    stack.append((cx - 1, cy))
                    stack.append((cx, cy + 1))
                    stack.append((cx, cy - 1))
                    
                    if filled_count % yield_step == 0:
                        yield img.copy()
        yield img

    @staticmethod
    def boundary_fill_generator(image: np.ndarray, x: int, y: int, 
                                fill_color: int, boundary_color: int, 
                                yield_step: int = 15) -> Generator[np.ndarray, None, None]:
        img = image.copy()
        rows, cols = img.shape
        if yield_step <= 0:
            raise ValueError("yield_step harus positif")
        if not (0 <= x < rows and 0 <= y < cols):
            yield img
            return
        
        if img[x, y] == boundary_color or img[x, y] == fill_color:
            yield img
            return

        stack = [(x, y)]
        filled_count = 0
        
        while stack:
            cx, cy = stack.pop()
            if 0 <= cx < rows and 0 <= cy < cols:
                if img[cx, cy] != boundary_color and img[cx, cy] != fill_color:
                    img[cx, cy] = fill_color
                    filled_count += 1
                    
                    stack.append((cx + 1, cy))
                    stack.append((cx - 1, cy))
                    stack.append((cx, cy + 1))
                    stack.append((cx, cy - 1))
                    
                    if filled_count % yield_step == 0:
                        yield img.copy()
        yield img

def run_side_by_side_animation():
    grid_size = 64
    fill_color = 2
    boundary_color = 1
    old_color = 3
    
    # Dapatkan setup grid
    grid_f, grid_b, seed = AnimatedFilling.generate_test_grids(grid_size)
    
    grid_f_disp = grid_f.copy()
    grid_b_disp = grid_b.copy()
    grid_f_disp[seed] = 4
    grid_b_disp[seed] = 4

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
    fig.suptitle('Komparasi Flood-Fill vs Boundary-Fill\nAlgoritma 4-Connected Iteratif dengan Rintangan', 
                 fontsize=16, fontweight='bold', y=0.95)

    # 0:White, 1:DarkGray(Boundary/Obstacle), 2:Blue(Fill), 3:LightBlue(OldArea), 4:Green(Seed)
    cmap = ListedColormap(['#FFFFFF', '#404040', '#007ACC', '#A9D0F5', '#228B22'])
    
    im_f = ax1.imshow(grid_f_disp, cmap=cmap, vmin=0, vmax=4, origin='lower')
    ax1.set_title(f"Flood-Fill\nTarget Area: Biru Muda", fontsize=12)
    ax1.axis('off')

    im_b = ax2.imshow(grid_b_disp, cmap=cmap, vmin=0, vmax=4, origin='lower')
    ax2.set_title(f"Boundary-Fill\nTarget Area: Batas Abu-abu", fontsize=12)
    ax2.axis('off')

    plt.tight_layout()

    gen_f = AnimatedFilling.flood_fill_generator(grid_f, seed[0], seed[1], fill_color, old_color, yield_step=20)
    gen_b = AnimatedFilling.boundary_fill_generator(grid_b, seed[0], seed[1], fill_color, boundary_color, yield_step=20)

    def update(frame):
        try:
            f_img = next(gen_f)
            im_f.set_data(f_img)
        except StopIteration:
            pass 
            
        try:
            b_img = next(gen_b)
            im_b.set_data(b_img)
        except StopIteration:
            pass 
            
        return [im_f, im_b]

    # Eksekusi Animasi (Frames dinaikkan ke 300 karena area lebih kompleks)
    ani = animation.FuncAnimation(
        fig, update, frames=300, 
        interval=30, blit=False, repeat=False
    )

    plt.show()

if __name__ == "__main__":
    run_side_by_side_animation()