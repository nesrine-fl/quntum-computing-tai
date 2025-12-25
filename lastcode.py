# --- IMPORTS ---
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.visualization import plot_histogram

#  Load Lena and extract 8x8 patch (Quantum demo)
lena = Image.open("lena.jpg").convert("L")
lena_np = np.array(lena)

patch = lena_np[0:8,0:8]   # small patch for Qiskit
patch_flat = patch.flatten()


#  Convert patch pixels to 8-bit

pixel_bits = [format(p, "08b") for p in patch_flat]


# Prepare watermark bits

watermark = "zombie"
wm_bits = ''.join(format(ord(c),'08b') for c in watermark)
wm_len = len(wm_bits)


# Build simple quantum circuit

num_color = 8      # 8 bits per color
num_pos = 6        # 8x8 patch → 64 pixels → 6 qubits for position
num_wm = 1         # watermark qubit
qc = QuantumCircuit(num_color+num_pos+num_wm, name="NEQR-WM")

color_qubits = list(range(0,8))
pos_qubits = list(range(8,14))
wm_qubit = 14

# Embed watermark bit into LSB (CNOT)
for i in range(64):
    wm_bit = int(wm_bits[i % wm_len])
    if wm_bit == 1:
        qc.x(wm_qubit)          # prepare watermark qubit
    qc.cx(wm_qubit, color_qubits[7])  # inject into LSB
    qc.reset(wm_qubit)


# # Show quantum circuit
# qc.draw("mpl")
# plt.show()


#  Simulate watermarked patch classically

watermarked_flat = []
for i in range(64):
    orig = patch_flat[i]
    wm_bit = int(wm_bits[i % wm_len])
    new_pixel = (orig & 0b11111110) | wm_bit
    watermarked_flat.append(new_pixel)
watermarked_patch = np.array(watermarked_flat).reshape(8,8)


#  Visualize patch before/after
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
plt.imshow(patch, cmap='gray')
plt.title("Original 8x8 patch")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(watermarked_patch, cmap='gray')
plt.title("Watermarked 8x8 patch")
plt.axis('off')
plt.show()


#  Full image classical LSB watermarking

pixels_full = lena_np.copy()
flat_full = pixels_full.flatten()
for i in range(len(flat_full)):
    wm_bit = int(wm_bits[i % wm_len])
    flat_full[i] = (flat_full[i] & 0b11111110) | wm_bit
watermarked_full = flat_full.reshape(pixels_full.shape)

# Difference map (green)
diff = (watermarked_full != pixels_full) * 255

plt.figure(figsize=(15,5))
plt.subplot(1,3,1)
plt.imshow(pixels_full, cmap='gray')
plt.title("Original full image")
plt.axis('off')

plt.subplot(1,3,2)
plt.imshow(watermarked_full, cmap='gray')
plt.title("Watermarked full image")
plt.axis('off')

plt.subplot(1,3,3)
plt.imshow(diff, cmap='Greens')
plt.title("Difference map (green = changed)")
plt.axis('off')
plt.show()





#part 5 : Extraction of Watermark from Watermarked Image

# Flatten pixels

pixels_flat = watermarked_full.flatten()

# Extract LSBs (watermark bits)

extracted_bits = [p & 1 for p in pixels_flat]

#  Convert bits → characters (8 bits = 1 char)

watermark_text = ""
wm_len = len("zombie")  # original watermark length
for i in range(wm_len):
    byte_bits = extracted_bits[i*8:(i+1)*8]
    byte_str = ''.join(map(str, byte_bits))
    watermark_text += chr(int(byte_str, 2))

print("Recovered watermark:", watermark_text)


#  Visualizations

plt.figure(figsize=(15,5))

# Watermarked image
plt.subplot(1,3,1)
plt.imshow(watermarked_full, cmap='gray')
plt.title("Watermarked Image")
plt.axis('off')


extracted_img = np.array(extracted_bits[:watermarked_full.size]).reshape(watermarked_full.shape) * 255
plt.subplot(1,3,2)
plt.imshow(extracted_img, cmap='gray')
plt.title("Extracted Watermark Bits")
plt.axis('off')


diff = (watermarked_full != np.array(Image.open("lena.jpg").convert("L"))) * 255
plt.subplot(1,3,3)
plt.imshow(diff, cmap='Greens')
plt.title("Difference Map")
plt.axis('off')

plt.show()




