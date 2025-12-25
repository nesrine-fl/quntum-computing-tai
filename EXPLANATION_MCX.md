# Explanation of MCX.py - Quantum Image Watermarking

## 📋 Overview
This code implements **Quantum Image Watermarking** using the **NEQR (Novel Enhanced Quantum Representation)** model. It demonstrates how to embed and extract watermarks in images using quantum circuits.

---

## 🎯 What the Code Does

### **Part 1: Watermark Injection (Embedding)**
**Goal**: Hide a watermark message ("zombie") inside an image using quantum circuits.

#### Step-by-Step Process:

1. **Classical Setup** (Lines 8-27)
   - Loads the image "lena.jpg" (or uses dummy data if missing)
   - Converts the watermark "zombie" to binary bits
   - Extracts the first bit of the watermark to embed
   - Takes a 2×2 pixel chunk from the image (4 pixels total)

2. **Quantum Circuit Setup** (Lines 28-32)
   - Creates a quantum circuit with **10 qubits**:
     - 2 qubits (0, 1) for position address
     - 8 qubits (2-9) for color data (8 bits = 256 grayscale values)
   - Circuit name: "NEQR-Word-WM"

3. **NEQR Encoding** (Lines 34-57)
   - **Superposition**: Applies Hadamard gates to position qubits (creates all possible position combinations)
   - **Entanglement**: For each pixel:
     - Uses X gates to select the specific pixel address (00, 01, 10, 11)
     - Uses **MCX (Multi-Controlled X) gates** to encode pixel color values into the color qubits
     - Resets the address qubits
   - This creates a quantum superposition where all pixels are encoded simultaneously

4. **Watermark Injection** (Lines 59-77)
   - Targets Pixel 0 (address 00) specifically
   - Uses X gates to isolate address 00
   - Applies an **MCX gate** to flip the LSB (Least Significant Bit) of Pixel 0 if needed
   - This embeds the watermark bit into the image without changing the visual appearance significantly

5. **Visualization** (Lines 79-90)
   - Draws the quantum circuit diagram
   - Shows the classical verification of the watermarking operation

---

### **Part 2: Watermark Extraction**
**Goal**: Retrieve the embedded watermark from the watermarked image using quantum measurement.

#### Step-by-Step Process:

1. **Classical Setup** (Lines 99-109)
   - Uses watermarked image data (or dummy data)
   - Prepares the watermarked LSB value to extract

2. **Quantum Circuit Setup** (Lines 111-113)
   - Creates extraction circuit "NEQR-Extraction"
   - Includes classical register for measurement results

3. **NEQR Encoding** (Lines 115-138)
   - Same process as injection: encodes watermarked image into quantum state
   - Creates superposition of all pixel positions with their color values

4. **Extraction Preparation** (Lines 140-152)
   - Isolates Pixel 0 (address 00) using X gates
   - Prepares the circuit for measurement

5. **Measurement** (Lines 154-161)
   - Measures the 8 color qubits (qubit 2 is the LSB containing the watermark)
   - The measurement result reveals the extracted watermark bit
   - Displays the circuit diagram

---

## 🔑 Key Quantum Concepts Used

### 1. **NEQR Model**
- **Position Qubits**: Encode pixel addresses (which pixel)
- **Color Qubits**: Encode pixel values (what color/intensity)
- Creates quantum superposition of all image pixels simultaneously

### 2. **MCX Gate (Multi-Controlled X)**
- Also called **CCNOT** or **Toffoli gate**
- Flips target qubit only when ALL control qubits are |1⟩
- Used to conditionally encode pixel values based on position

### 3. **LSB Watermarking**
- Modifies the **Least Significant Bit** of pixel values
- Invisible to human eye (changes brightness by ±1 out of 256)
- Perfect for hiding information

### 4. **Quantum Superposition & Entanglement**
- Position qubits in superposition = all addresses simultaneously
- Entanglement = position and color are linked
- Allows quantum parallel processing

---

## 💡 Why This Approach is Powerful

1. **Quantum Parallelism**: All pixels encoded simultaneously in superposition
2. **Minimal Visual Impact**: LSB changes are imperceptible
3. **Secure**: Quantum properties make tampering detectable
4. **Scalable**: Can be extended to larger images and more complex watermarks

---

## 📊 Code Structure Summary

```
MCX.py
├── Part 1: Watermark Injection
│   ├── Classical data preparation
│   ├── NEQR quantum encoding
│   ├── MCX-based watermark embedding
│   └── Circuit visualization
│
└── Part 2: Watermark Extraction
    ├── Watermarked image preparation
    ├── NEQR quantum encoding
    ├── Address isolation for measurement
    └── Circuit visualization
```

---

## 🎓 Important Technical Details

### Qubit Allocation:
- **Qubits 0-1**: Position address (2 bits = 4 positions: 00, 01, 10, 11)
- **Qubits 2-9**: Color data (8 bits = 0-255 grayscale values)
- **Total**: 10 qubits for 2×2 image chunk

### MCX Gate Usage:
- **Encoding**: `qc.mcx([0, 1], 2 + bit_idx)` - Encodes pixel color bits
- **Watermarking**: `qc.mcx([0, 1], 2)` - Flips LSB when address is 00

### Address Mapping:
- **Pixel 0**: Address 00 (no X gates needed)
- **Pixel 1**: Address 01 (X on qubit 0)
- **Pixel 2**: Address 10 (X on qubit 1)
- **Pixel 3**: Address 11 (X on both qubits 0 and 1)

---

## ✅ Does This Match Project 15 Requirements?

**To determine if this matches Project 15, you need:**

1. **Check if Project 15 requires:**
   - ✅ Quantum image watermarking
   - ✅ NEQR model implementation
   - ✅ MCX gate usage
   - ✅ LSB watermarking method
   - ✅ Both embedding and extraction
   - ✅ Quantum circuit visualization

2. **If Project 15 asks for:**
   - Image watermarking using quantum computing → **YES, MATCHES**
   - NEQR representation → **YES, MATCHES**
   - MCX gates for controlled operations → **YES, MATCHES**
   - Complete watermarking pipeline (embed + extract) → **YES, MATCHES**

3. **Potential requirements that might need verification:**
   - Specific image size (code uses 2×2 chunk, may need full image)
   - Specific watermark format (code uses "zombie" text)
   - Performance benchmarks
   - Comparison with classical methods

---

## 📝 Quick Answer for Presentation

**"Does this code match Project 15?"**

**SHORT ANSWER**: 
> **YES** - This code implements a complete quantum image watermarking system using NEQR model with MCX gates for both watermark embedding and extraction, which is typically required for quantum watermarking projects.

**If Project 15 specifically requires:**
- Quantum image watermarking → ✅ **MATCHES**
- NEQR model → ✅ **MATCHES**  
- MCX gates → ✅ **MATCHES**
- Embedding + Extraction → ✅ **MATCHES**

---

## 🔍 What to Check Against Project 15 Requirements

1. **Read the project description carefully**
2. **Compare with this code's features:**
   - [ ] Quantum circuits ✓
   - [ ] NEQR encoding ✓
   - [ ] MCX gates ✓
   - [ ] Watermark embedding ✓
   - [ ] Watermark extraction ✓
   - [ ] Circuit visualization ✓
3. **Note any missing requirements** (e.g., error correction, robustness tests, etc.)

---

## 📚 Key Terms to Remember

- **NEQR**: Novel Enhanced Quantum Representation
- **MCX**: Multi-Controlled X gate (Toffoli gate)
- **LSB**: Least Significant Bit
- **Superposition**: Quantum state where qubit exists in multiple states simultaneously
- **Entanglement**: Quantum correlation between qubits
- **Qubit**: Quantum bit (basic unit of quantum information)

---

*This explanation is designed to be easy to read, remember, and present. The code demonstrates advanced quantum computing concepts applied to image watermarking.*

