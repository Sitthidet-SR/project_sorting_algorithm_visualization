# 🔢 Sorting Algorithm Visualization

แอปพลิเคชัน Python + PyQt6 สำหรับแสดง Visualization การเปรียบเทียบอัลกอริทึม Sorting แบบ Real-time พร้อมคำอธิบายการทำงานแบบละเอียด

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PyQt6](https://img.shields.io/badge/PyQt6-6.7.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 สารบัญ

- [ฟีเจอร์](#-ฟีเจอร์)
- [ภาพหน้าจอ](#-ภาพหน้าจอ)
- [การติดตั้ง](#-การติดตั้ง)
- [การใช้งาน](#-การใช้งาน)
- [อัลกอริทึม](#-อัลกอริทึม)
- [โครงสร้างโปรเจค](#-โครงสร้างโปรเจค)
- [ผู้พัฒนา](#-ผู้พัฒนา)

## ✨ ฟีเจอร์

### 🎯 ฟีเจอร์หลัก
- ⚡ **เปรียบเทียบ 3 อัลกอริทึม**: Bubble Sort, Merge Sort, Quick Sort
- 📊 **Visualization แบบ Real-time**: ดูการทำงานของแต่ละอัลกอริทึมพร้อมกัน
- ⏱️ **วัดประสิทธิภาพ**: แสดงเวลาที่ใช้และจำนวนครั้งที่เปรียบเทียบ
- 🎨 **สีสันสวยงาม**: แสดงสถานะการทำงานด้วยสีที่แตกต่างกัน
- 📖 **คำอธิบายละเอียด**: หน้าต่างแสดงหลักการทำงานของแต่ละอัลกอริทึม

### 🎮 การควบคุม
- 🔄 **สร้างข้อมูลใหม่**: สุ่มข้อมูลใหม่ได้ทันที
- ▶️ **เริ่ม/หยุด**: ควบคุมการทำงานของอัลกอริทึม
- ⏸️ **Pause/Resume**: หยุดชั่วคราวและทำต่อได้
- ⏹️ **Stop**: หยุดการทำงานทั้งหมด
- 📊 **ปรับจำนวนข้อมูล**: เลือกได้ 10-500 ตัว

### 🎨 การแสดงผล
- 🔵 **สีน้ำเงิน**: ข้อมูลที่ยังไม่ได้เรียง
- 🔴 **สีแดง**: ข้อมูลที่กำลังเปรียบเทียบ
- 🟢 **สีเขียว**: ข้อมูลที่เรียงเสร็จแล้ว

## 🖼️ ภาพหน้าจอ

```
┌─────────────────────────────────────────────────────────────┐
│          🎯 Sorting Algorithm Visualization                 │
├─────────────────────────────────────────────────────────────┤
│  📊 จำนวนข้อมูล: [50] 🔄 สร้างข้อมูลใหม่ ▶️ เริ่มเรียงข้อมูล │
│  ⏸️ หยุดชั่วคราว ⏹️ หยุดการทำงาน 📚 คำอธิบายอัลกอริทึม      │
├─────────────────────────────────────────────────────────────┤
│  📌 Bubble Sort    │  📌 Merge Sort    │  📌 Quick Sort     │
│  ┌───────────────┐ │ ┌───────────────┐ │ ┌───────────────┐ │
│  │   ▂▄▆█▆▄▂    │ │ │   ▂▄▆█▆▄▂    │ │ │   ▂▄▆█▆▄▂    │ │
│  │  ▂▄▆█▆▄▂     │ │ │  ▂▄▆█▆▄▂     │ │ │  ▂▄▆█▆▄▂     │ │
│  └───────────────┘ │ └───────────────┘ │ └───────────────┘ │
│  ⏱️ เวลา: 2.34s   │ ⏱️ เวลา: 0.45s   │ ⏱️ เวลา: 0.38s   │
│  🔄 เปรียบเทียบ:   │ 🔄 เปรียบเทียบ:   │ 🔄 เปรียบเทียบ:   │
│     1,225 ครั้ง    │    245 ครั้ง      │    198 ครั้ง      │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 การติดตั้ง

### ความต้องการของระบบ
- Python 3.8 หรือสูงกว่า
- pip (Python package manager)
- PyQt6 และ dependencies

### ขั้นตอนการติดตั้ง

#### 1. Clone หรือ Download โปรเจค
```bash
git clone https://github.com/Sitthidet-SR/sorting-visualization.git
cd sorting-visualization
```

#### 2. สร้าง Virtual Environment (แนะนำ)
```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

#### 3. ติดตั้ง Dependencies
```bash
pip install -r requirements.txt
```

#### 4. แก้ไขปัญหา (ถ้ามี)

**สำหรับ Linux:**
หากพบปัญหา PyQt6 ให้ติดตั้ง Qt dependencies:
```bash
sudo apt update
sudo apt install libxcb-xinerama0 libxcb-cursor0 libxkbcommon-x11-0 \
                 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 \
                 libxcb-randr0 libxcb-render-util0 libxcb-shape0
```

**ทางเลือก: ใช้ PySide6 แทน PyQt6**
```bash
pip uninstall PyQt6 PyQt6-Qt6 -y
pip install PySide6
# แก้ไข import ใน main.py และ algorithm_info.py จาก PyQt6 เป็น PySide6
```

## 📖 การใช้งาน

### เริ่มต้นใช้งาน
```bash
python main.py
```

### ขั้นตอนการใช้งาน

1. **เลือกจำนวนข้อมูล**
   - ใช้ SpinBox เลือกจำนวนข้อมูล (10-500)
   - ค่าเริ่มต้น: 50 ตัว

2. **สร้างข้อมูลสุ่ม**
   - กดปุ่ม "🔄 สร้างข้อมูลใหม่"
   - ข้อมูลจะถูกสุ่มใหม่ทุกครั้ง

3. **เริ่มการเรียงลำดับ**
   - กดปุ่ม "▶️ เริ่มเรียงข้อมูล"
   - ดู Visualization ทั้ง 3 อัลกอริทึมทำงานพร้อมกัน

4. **ควบคุมการทำงาน**
   - **⏸️ หยุดชั่วคราว**: หยุดชั่วคราว (เวลาจะหยุดนับ)
   - **▶️ ทำต่อ**: ทำงานต่อจากจุดที่หยุด
   - **⏹️ หยุดการทำงาน**: หยุดทั้งหมด

5. **ดูคำอธิบาย**
   - กดปุ่ม "📚 คำอธิบายอัลกอริทึม"
   - อ่านหลักการทำงานแบบละเอียด

## 🧮 อัลกอริทึม

### 🔵 Bubble Sort
**หลักการ:** เปรียบเทียบคู่ติดกันและสลับที่

**Complexity:**
- Time: O(n²) - Best: O(n), Worst: O(n²)
- Space: O(1)

**จุดเด่น:**
- ✅ เข้าใจง่าย เหมาะสำหรับการเรียนรู้
- ✅ ไม่ต้องใช้หน่วยความจำเพิ่มเติม
- ✅ Stable Sort

**จุดด้อย:**
- ❌ ช้ามากเมื่อข้อมูลมีจำนวนมาก
- ❌ ไม่เหมาะสำหรับข้อมูลขนาดใหญ่

### 🟣 Merge Sort
**หลักการ:** แบ่งครึ่งและรวมอย่างเรียงลำดับ (Divide and Conquer)

**Complexity:**
- Time: O(n log n) - ทุกกรณี
- Space: O(n)

**จุดเด่น:**
- ✅ เร็วและมีประสิทธิภาพสูง
- ✅ เวลาทำงานคงที่
- ✅ Stable Sort
- ✅ เหมาะสำหรับข้อมูลขนาดใหญ่

**จุดด้อย:**
- ❌ ต้องใช้หน่วยความจำเพิ่มเติม O(n)
- ❌ ซับซ้อนกว่า Bubble Sort

### 🟠 Quick Sort
**หลักการ:** เลือก pivot และแบ่งกลุ่มซ้าย-ขวา

**Complexity:**
- Time: O(n log n) average, O(n²) worst
- Space: O(log n)

**จุดเด่น:**
- ✅ เร็วที่สุดในหลายกรณี
- ✅ ใช้หน่วยความจำน้อย
- ✅ เป็นที่นิยมใช้งานจริง

**จุดด้อย:**
- ❌ Worst case อาจช้าเท่า O(n²)
- ❌ ไม่ใช่ Stable Sort
- ❌ ประสิทธิภาพขึ้นกับการเลือก pivot

## 📁 โครงสร้างโปรเจค

```
sorting-visualization/
├── main.py                 # ไฟล์หลักของแอปพลิเคชัน
├── algorithm_info.py       # หน้าต่างคำอธิบายอัลกอริทึม
├── requirements.txt        # Python dependencies
├── README.md              # เอกสารนี้
└── .gitignore            # Git ignore file
```

### ไฟล์สำคัญ

**main.py**
- `SortVisualizer`: คลาสสำหรับแสดง visualization
- `MainWindow`: หน้าต่างหลักของแอปพลิเคชัน
- `bubble_sort_async()`: Bubble Sort แบบ asynchronous
- `merge_sort_async()`: Merge Sort แบบ asynchronous
- `quick_sort_async()`: Quick Sort แบบ asynchronous

**algorithm_info.py**
- `AlgorithmInfoDialog`: หน้าต่างแสดงคำอธิบายอัลกอริทึม
- มี 4 แท็บ: Bubble Sort, Merge Sort, Quick Sort, เปรียบเทียบ

## 🎓 การเรียนรู้

### แนะนำการเลือกใช้อัลกอริทึม

| สถานการณ์ | อัลกอริทึมที่แนะนำ |
|-----------|-------------------|
| ข้อมูลน้อย (< 50) | Bubble Sort, Quick Sort |
| ข้อมูลปานกลาง (50-1000) | Quick Sort |
| ข้อมูลมาก (> 1000) | Merge Sort, Quick Sort |
| ต้องการ Stable Sort | Merge Sort, Bubble Sort |
| หน่วยความจำจำกัด | Quick Sort, Bubble Sort |
| ต้องการความเร็วแน่นอน | Merge Sort |

### คำศัพท์

- **Time Complexity**: จำนวนขั้นตอนที่ต้องทำ
- **Space Complexity**: หน่วยความจำที่ต้องใช้เพิ่มเติม
- **Stable Sort**: ลำดับของข้อมูลที่มีค่าเท่ากันจะไม่เปลี่ยน
- **In-place**: ไม่ต้องใช้หน่วยความจำเพิ่มเติมมาก

## 👨‍💻 ผู้พัฒนา

**Jack_iT**
- 📧 Email: Sitthidet.SR@gmail.com
- 🐙 GitHub: [@Sitthidet-SR](https://github.com/Sitthidet-SR)

## 📄 License

โปรเจคนี้เป็น Open Source ภายใต้ MIT License

## 🙏 ขอบคุณ

- PyQt6 - สำหรับ GUI framework
- Python Community - สำหรับเครื่องมือและไลบรารีที่ยอดเยี่ยม

## 🐛 พบปัญหา?

หากพบปัญหาหรือมีข้อเสนอแนะ กรุณา:
1. เปิด Issue ใน GitHub
2. ส่งอีเมลถึง Sitthidet.SR@gmail.com

## 🔄 การอัปเดต

### Version 1.0.0 (2025)
- ✨ เปิดตัวครั้งแรก
- 🎨 Visualization 3 อัลกอริทึม
- 📖 คำอธิบายแบบละเอียด
- ⏸️ ระบบ Pause/Resume
- 🎮 ควบคุมการทำงานได้สมบูรณ์

---

⭐ ถ้าชอบโปรเจคนี้ อย่าลืมกด Star ใน GitHub นะครับ!
