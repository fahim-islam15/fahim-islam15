<div align="center">

<img src="./banner.webp" width="100%" alt="Fahim Islam"/>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=20&pause=1200&color=00E5FF&center=true&vCenter=true&width=640&lines=Turning+ASM+charts+into+silicon;FSM+%2B+Datapath+%7C+Moore+machines;RTL+%E2%86%92+GDSII+on+sky130;Building+games%2C+radios+and+radar+on+FPGAs)](https://git.io/typing-svg)

![Profile Views](https://komarev.com/ghpvc/?username=fahim-islam15&label=Profile%20Views&color=00e5ff&style=flat-square)
![EEE](https://img.shields.io/badge/EEE-AIUB-0f4c5c?style=flat-square)
![Focus](https://img.shields.io/badge/Focus-Digital%20IC%20%2F%20FPGA-00e5ff?style=flat-square)
![PDK](https://img.shields.io/badge/PDK-sky130-333?style=flat-square)

</div>

---

## 👋 About Me

Third-year **Electrical & Electronic Engineering** student at **American International University-Bangladesh (AIUB)**, obsessed with real hardware, from RTL and silicon down to analog design.

- 🔬 Focus: **digital IC & FPGA design**
- 🧠 Strong on **RTL / SystemVerilog**, **FSM-datapath methodology** and **DSP concepts**
- 🏭 Pushing designs through the **RTL-to-GDSII** flow on **sky130**
- 🔌 Comfortable on the analog side too: **5T OTA** and **PPG front-end** design
- 🎮 Building things that are fun: games, displays, radios, radar
- 🎯 Currently exploring **capstone** directions

---

## 🧭 Focus Areas

| Area | What I do |
|---|---|
| 🧱 **Digital design** | ASM chart → RTL, FSM/datapath separation, Moore machines, testbench-driven verification |
| 🏭 **ASIC flow** | RTL → synthesis → place & route → GDSII with LibreLane on sky130, padring / chip-top integration |
| 📡 **DSP on FPGA** | FMCW radar (FFT, CFAR), LoRa receiver, lossless audio compression |
| 🔌 **Analog** | Transistor-level design in xschem, simulation in ngspice, layout in magic, LVS with netgen |
| 🛠️ **Embedded** | ESP32-based displays, wearables and haptic devices |
| 🔬 **Research** | Post-layout power studies on a RISC-V ALU, 6G applications literature |

---

## 🚀 Projects

### 🧠 Digital / FPGA

| Project | What it is | Stack |
|---|---|---|
| 🟡 **Pac-Man FPGA Clone** | From-scratch Pac-Man arcade hardware for the Sipeed TangNano9K | SystemVerilog · FPGA |
| ⭕ **Tic Tac Toe** | FPGA game with PKG / FSM / DATAPATH / TOP / TB structure | SystemVerilog |
| 🖥️ **VGA Controller** | VESA 800×600 @ 60 Hz controller (PKG / FSM / DP / TOP) | SystemVerilog |
| 🛰️ **Radar Detection Pipeline** | FMCW → FFT → CFAR aerial vehicle detection on FPGA | DSP · FPGA |
| 📡 **LoRa Receiver** | SX127x-based LoRa RX implemented on FPGA | SystemVerilog |
| 🧮 **MMA Core** | GPU-style matrix multiply-accumulate (Tensor Core-like) core | SystemVerilog |

### 🏭 ASIC / Silicon

| Project | What it is | Stack |
|---|---|---|
| 🔢 **mul3x3 ASIC** | 3×3 unsigned sequential multiplier through RTL-to-GDSII | sky130 · LibreLane |
| 🗜️ **GRC_TOP + Padring** | Golomb-Rice style codec hardened on sky130, with a padring `chip_top` built around it | sky130 · LibreLane |
| 🎧 **Lossless Audio Codec** | Encoder + decoder as an ASIC portfolio project | RTL · ASIC |
| 🔋 **Low-Power RISC-V ALU Study** | Controlled post-layout study of partitioning, clock gating and operand isolation in a 32-bit ALU | RTL · Post-layout |

### 🔌 Analog

| Project | What it is | Stack |
|---|---|---|
| 📈 **5T OTA** | Simple 5-transistor amplifier through the full open-source analog flow | xschem · ngspice · magic · netgen |
| ❤️ **PPG Pulse Sensor** | Analog photoplethysmography front-end circuit design | Analog |

### 🤖 Embedded / Hardware

| Project | What it is | Stack |
|---|---|---|
| ✈️ **PFD Display** | Primary flight display with artificial horizon on a round GC9A01 LCD | ESP32-C3 |
| 🌍 **Live Flight Tracker** | Single-flight live tracker with a topographic-style UI on a round 240×240 LCD | ESP32-C3 |
| 🦯 **Blind-Assist Helmet** | Sensory-substitution helmet with haptic feedback from spatial sensing | ESP32 |
| 🎫 **DEF CON-style Badge** | Wearable conference badge with an LED matrix | XIAO ESP32-C6 |
| ⌨️ **Micropad** | Custom macro pad: 3×2 key matrix and two rotary encoders, designed in KiCad | Arduino Pro Micro · KiCad |

> 📌 Pin your favourites and link each project to its repo.

---

## 🔄 Design Flow

```text
 ASM chart ─► RTL (SystemVerilog) ─► Testbench ─► FPGA (TangNano9K)
                    │
                    └─► LibreLane ─► synthesis ─► P&R ─► GDSII (sky130)

 xschem ─► ngspice ─► magic ─► netgen (LVS)        ← analog flow
```

---

## 🛠️ Toolbox

**Languages & HDL**

![SystemVerilog](https://img.shields.io/badge/SystemVerilog-0f4c5c?style=for-the-badge)
![Verilog](https://img.shields.io/badge/Verilog-1f6f8b?style=for-the-badge)
![C++](https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![MATLAB](https://img.shields.io/badge/MATLAB-0076A8?style=for-the-badge)
![LaTeX](https://img.shields.io/badge/LaTeX-008080?style=for-the-badge&logo=latex&logoColor=white)

**Silicon & EDA**

![sky130](https://img.shields.io/badge/SkyWater_sky130-333?style=for-the-badge)
![LibreLane](https://img.shields.io/badge/LibreLane-0d1117?style=for-the-badge)
![xschem](https://img.shields.io/badge/xschem-1f6f8b?style=for-the-badge)
![ngspice](https://img.shields.io/badge/ngspice-0f4c5c?style=for-the-badge)
![magic](https://img.shields.io/badge/magic-333?style=for-the-badge)
![netgen](https://img.shields.io/badge/netgen-0d1117?style=for-the-badge)

**Hardware & Boards**

![FPGA](https://img.shields.io/badge/FPGA-00b4d8?style=for-the-badge)
![TangNano9K](https://img.shields.io/badge/Sipeed_TangNano9K-00b4d8?style=for-the-badge)
![ESP32](https://img.shields.io/badge/ESP32-E7352C?style=for-the-badge&logo=espressif&logoColor=white)
![KiCad](https://img.shields.io/badge/KiCad-314CB0?style=for-the-badge&logo=kicad&logoColor=white)

**Workflow**

![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

**Methodology:** ASM chart → RTL · FSM/datapath separation · Moore machines · package-defined enums · testbench-driven verification

---

## 📊 GitHub Stats

<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=fahim-islam15&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0d1117" />
<img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=fahim-islam15&layout=compact&theme=tokyonight&hide_border=true&bg_color=0d1117" />

<img src="https://github-readme-streak-stats.herokuapp.com/?user=fahim-islam15&theme=tokyonight&hide_border=true&background=0d1117" height="170" />

</div>

---

## 🔭 What I'm Exploring

- 🎓 Capstone project ideas
- 🏭 More tape-out-style ASIC flows on open-source PDKs
- 🔋 Low-power digital design: clock gating, operand isolation, post-layout analysis
- 📶 DSP-heavy FPGA pipelines (radar, radio, audio)
- 🔌 Analog building blocks on sky130 (OTAs, front-ends)

---

## 📬 Let's Connect

Open to collaborating on **FPGA, ASIC and DSP** projects, and always happy to talk digital design.

<div align="center">

[![Email](https://img.shields.io/badge/Email-0f4c5c?style=for-the-badge&logo=gmail&logoColor=white)](mailto:YOUR_EMAIL)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/YOUR_LINKEDIN)

```systemverilog
  always_ff @(posedge coffee) begin
      code <= more_code;
  end
```

<img src="./footer.webp" width="100%" alt=""/>

</div>
