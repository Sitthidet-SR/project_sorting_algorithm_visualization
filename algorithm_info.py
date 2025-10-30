"""
หน้าต่างแสดงคำอธิบายการทำงานของอัลกอริทึม Sorting
"""
from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QTabWidget, 
                             QTextEdit, QPushButton, QLabel)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class AlgorithmInfoDialog(QDialog):
    """หน้าต่างแสดงคำอธิบายอัลกอริทึมแบบละเอียด"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("📚 คำอธิบายอัลกอริทึม Sorting")
        self.setGeometry(100, 100, 900, 700)
        self.setStyleSheet("background-color: #ecf0f1;")
        
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Header
        header = QLabel("📖 คำอธิบายการทำงานของอัลกอริทึม Sorting")
        header.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setStyleSheet("""
            color: #2c3e50;
            padding: 15px;
            background-color: white;
            border-radius: 10px;
            margin-bottom: 10px;
        """)
        layout.addWidget(header)
        
        # Tab Widget
        tabs = QTabWidget()
        tabs.setFont(QFont("Arial", 11))
        tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 2px solid #bdc3c7;
                background-color: white;
                border-radius: 5px;
            }
            QTabBar::tab {
                background-color: #bdc3c7;
                color: #2c3e50;
                padding: 10px 20px;
                margin-right: 2px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
            }
            QTabBar::tab:selected {
                background-color: #3498db;
                color: white;
            }
            QTabBar::tab:hover {
                background-color: #5dade2;
            }
        """)
        
        # เพิ่ม tabs
        tabs.addTab(self.create_bubble_sort_tab(), "🔵 Bubble Sort")
        tabs.addTab(self.create_merge_sort_tab(), "🟣 Merge Sort")
        tabs.addTab(self.create_quick_sort_tab(), "🟠 Quick Sort")
        tabs.addTab(self.create_comparison_tab(), "📊 เปรียบเทียบ")
        
        layout.addWidget(tabs)
        
        # ปุ่มปิด
        close_btn = QPushButton("✖️ ปิดหน้าต่าง")
        close_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        close_btn.clicked.connect(self.close)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        layout.addWidget(close_btn)
    
    def create_text_widget(self, content):
        """สร้าง QTextEdit สำหรับแสดงเนื้อหา"""
        text_edit = QTextEdit()
        text_edit.setReadOnly(True)
        text_edit.setHtml(content)
        text_edit.setFont(QFont("Arial", 11))
        return text_edit
    
    def create_bubble_sort_tab(self):
        """สร้าง tab สำหรับ Bubble Sort"""
        content = """
        <h2 style="color: #3498db;">🔵 Bubble Sort (การเรียงแบบฟองสบู่)</h2>
        
        <h3 style="color: #e67e22;">📌 หลักการทำงาน</h3>
        <p>Bubble Sort เป็นอัลกอริทึมที่ง่ายที่สุดในการเรียงลำดับข้อมูล โดยทำงานดังนี้:</p>
        <ol>
            <li><b>เปรียบเทียบคู่ติดกัน:</b> เปรียบเทียบข้อมูล 2 ตัวที่อยู่ติดกัน</li>
            <li><b>สลับที่:</b> ถ้าตัวหน้ามากกว่าตัวหลัง ให้สลับที่กัน</li>
            <li><b>ทำซ้ำ:</b> ทำแบบนี้ไปเรื่อยๆ จนกว่าข้อมูลจะเรียงลำดับ</li>
            <li><b>ค่าที่มากที่สุด "ลอยขึ้น":</b> ในแต่ละรอบ ค่าที่มากที่สุดจะ "ลอยขึ้น" ไปอยู่ท้ายสุด</li>
        </ol>
        
        <h3 style="color: #e67e22;">💡 ตัวอย่างการทำงาน</h3>
        <pre style="background-color: #f8f9fa; padding: 10px; border-radius: 5px;">
ข้อมูลเริ่มต้น: [5, 3, 8, 4, 2]

รอบที่ 1:
  [5, 3, 8, 4, 2] → เปรียบเทียบ 5 กับ 3 → สลับที่
  [3, 5, 8, 4, 2] → เปรียบเทียบ 5 กับ 8 → ไม่สลับ
  [3, 5, 8, 4, 2] → เปรียบเทียบ 8 กับ 4 → สลับที่
  [3, 5, 4, 8, 2] → เปรียบเทียบ 8 กับ 2 → สลับที่
  [3, 5, 4, 2, 8] ← 8 ลอยขึ้นไปท้ายสุดแล้ว!

รอบที่ 2:
  [3, 5, 4, 2, 8] → เปรียบเทียบ 3 กับ 5 → ไม่สลับ
  [3, 5, 4, 2, 8] → เปรียบเทียบ 5 กับ 4 → สลับที่
  [3, 4, 5, 2, 8] → เปรียบเทียบ 5 กับ 2 → สลับที่
  [3, 4, 2, 5, 8] ← 5 ลอยขึ้นไปแล้ว!

... ทำต่อไปจนเรียงเสร็จ
ผลลัพธ์: [2, 3, 4, 5, 8]
        </pre>
        
        <h3 style="color: #e67e22;">⚡ Complexity Analysis</h3>
        <ul>
            <li><b>Time Complexity:</b>
                <ul>
                    <li>Best Case: O(n) - เมื่อข้อมูลเรียงอยู่แล้ว</li>
                    <li>Average Case: O(n²)</li>
                    <li>Worst Case: O(n²) - เมื่อข้อมูลเรียงกลับกัน</li>
                </ul>
            </li>
            <li><b>Space Complexity:</b> O(1) - ไม่ต้องใช้หน่วยความจำเพิ่มเติม</li>
        </ul>
        
        <h3 style="color: #27ae60;">✅ จุดเด่น</h3>
        <ul>
            <li>เข้าใจง่าย เหมาะสำหรับการเรียนรู้</li>
            <li>ไม่ต้องใช้หน่วยความจำเพิ่มเติม</li>
            <li>เขียนโค้ดง่าย</li>
            <li>Stable Sort (ลำดับของข้อมูลที่เท่ากันจะไม่เปลี่ยน)</li>
        </ul>
        
        <h3 style="color: #e74c3c;">❌ จุดด้อย</h3>
        <ul>
            <li>ช้ามากเมื่อข้อมูลมีจำนวนมาก (O(n²))</li>
            <li>ไม่เหมาะสำหรับข้อมูลขนาดใหญ่</li>
            <li>ต้องเปรียบเทียบหลายครั้ง</li>
        </ul>
        
        <h3 style="color: #9b59b6;">🎯 เหมาะสำหรับ</h3>
        <ul>
            <li>ข้อมูลขนาดเล็ก (น้อยกว่า 50 ตัว)</li>
            <li>การเรียนรู้พื้นฐานอัลกอริทึม</li>
            <li>ข้อมูลที่เรียงอยู่แล้วเกือบหมด</li>
        </ul>
        """
        return self.create_text_widget(content)
    
    def create_merge_sort_tab(self):
        """สร้าง tab สำหรับ Merge Sort"""
        content = """
        <h2 style="color: #9b59b6;">🟣 Merge Sort (การเรียงแบบผสาน)</h2>
        
        <h3 style="color: #e67e22;">📌 หลักการทำงาน</h3>
        <p>Merge Sort ใช้หลักการ <b>Divide and Conquer</b> (แบ่งแยกและเอาชนะ):</p>
        <ol>
            <li><b>Divide (แบ่ง):</b> แบ่งข้อมูลออกเป็น 2 ส่วนเท่าๆ กัน</li>
            <li><b>Conquer (เอาชนะ):</b> เรียงลำดับแต่ละส่วนแยกกัน (ใช้ Recursion)</li>
            <li><b>Merge (ผสาน):</b> รวมข้อมูลที่เรียงแล้วเข้าด้วยกัน</li>
        </ol>
        
        <h3 style="color: #e67e22;">💡 ตัวอย่างการทำงาน</h3>
        <pre style="background-color: #f8f9fa; padding: 10px; border-radius: 5px;">
ข้อมูลเริ่มต้น: [38, 27, 43, 3, 9, 82, 10]

ขั้นตอนที่ 1: แบ่งข้อมูล (Divide)
                [38, 27, 43, 3, 9, 82, 10]
                       /              \
            [38, 27, 43, 3]        [9, 82, 10]
               /        \             /      \
          [38, 27]    [43, 3]     [9, 82]   [10]
           /    \      /    \      /    \
         [38]  [27]  [43]  [3]   [9]  [82]

ขั้นตอนที่ 2: ผสานข้อมูล (Merge)
         [27, 38]    [3, 43]     [9, 82]   [10]
               \        /             \      /
            [3, 27, 38, 43]        [9, 10, 82]
                       \              /
                [3, 9, 10, 27, 38, 43, 82]
        </pre>
        
        <h3 style="color: #e67e22;">🔄 การ Merge (ผสาน)</h3>
        <p>การผสาน 2 array ที่เรียงแล้ว:</p>
        <pre style="background-color: #f8f9fa; padding: 10px; border-radius: 5px;">
Array 1: [3, 27, 38]
Array 2: [9, 10, 43]

เปรียบเทียบ: 3 < 9  → เอา 3   → [3]
เปรียบเทียบ: 27 > 9  → เอา 9   → [3, 9]
เปรียบเทียบ: 27 > 10 → เอา 10  → [3, 9, 10]
เปรียบเทียบ: 27 < 43 → เอา 27  → [3, 9, 10, 27]
เปรียบเทียบ: 38 < 43 → เอา 38  → [3, 9, 10, 27, 38]
Array 1 หมดแล้ว → เอา 43 → [3, 9, 10, 27, 38, 43]
        </pre>
        
        <h3 style="color: #e67e22;">⚡ Complexity Analysis</h3>
        <ul>
            <li><b>Time Complexity:</b>
                <ul>
                    <li>Best Case: O(n log n)</li>
                    <li>Average Case: O(n log n)</li>
                    <li>Worst Case: O(n log n)</li>
                    <li>→ เวลาคงที่ไม่ว่าข้อมูลจะเรียงอย่างไร!</li>
                </ul>
            </li>
            <li><b>Space Complexity:</b> O(n) - ต้องใช้หน่วยความจำเพิ่มเติม</li>
        </ul>
        
        <h3 style="color: #27ae60;">✅ จุดเด่น</h3>
        <ul>
            <li>เร็วและมีประสิทธิภาพสูง O(n log n)</li>
            <li>เวลาทำงานคงที่ (Predictable Performance)</li>
            <li>Stable Sort</li>
            <li>เหมาะสำหรับข้อมูลขนาดใหญ่</li>
            <li>ทำงานได้ดีกับ Linked List</li>
        </ul>
        
        <h3 style="color: #e74c3c;">❌ จุดด้อย</h3>
        <ul>
            <li>ต้องใช้หน่วยความจำเพิ่มเติม O(n)</li>
            <li>ซับซ้อนกว่า Bubble Sort</li>
            <li>ไม่เหมาะสำหรับข้อมูลขนาดเล็กมาก</li>
        </ul>
        
        <h3 style="color: #9b59b6;">🎯 เหมาะสำหรับ</h3>
        <ul>
            <li>ข้อมูลขนาดใหญ่</li>
            <li>ต้องการความเร็วที่แน่นอน</li>
            <li>ต้องการ Stable Sort</li>
            <li>การเรียงข้อมูลใน External Storage</li>
        </ul>
        """
        return self.create_text_widget(content)
    
    def create_quick_sort_tab(self):
        """สร้าง tab สำหรับ Quick Sort"""
        content = """
        <h2 style="color: #e67e22;">🟠 Quick Sort (การเรียงแบบเร็ว)</h2>
        
        <h3 style="color: #e67e22;">📌 หลักการทำงาน</h3>
        <p>Quick Sort ใช้หลักการ <b>Divide and Conquer</b> โดยเลือก <b>Pivot</b>:</p>
        <ol>
            <li><b>เลือก Pivot:</b> เลือกตัวอ้างอิง (มักเป็นตัวสุดท้าย)</li>
            <li><b>Partition:</b> แบ่งข้อมูลเป็น 2 กลุ่ม
                <ul>
                    <li>กลุ่มซ้าย: ค่าน้อยกว่า pivot</li>
                    <li>กลุ่มขวา: ค่ามากกว่า pivot</li>
                </ul>
            </li>
            <li><b>Recursion:</b> ทำซ้ำกับแต่ละกลุ่ม</li>
        </ol>
        
        <h3 style="color: #e67e22;">💡 ตัวอย่างการทำงาน</h3>
        <pre style="background-color: #f8f9fa; padding: 10px; border-radius: 5px;">
ข้อมูลเริ่มต้น: [10, 7, 8, 9, 1, 5]
เลือก Pivot = 5 (ตัวสุดท้าย)

ขั้นตอนที่ 1: Partition
  [10, 7, 8, 9, 1, 5]
   ↓   ↓  ↓  ↓  ↓  ↑ (pivot)
  
  เปรียบเทียบกับ pivot (5):
  - 10 > 5 → อยู่ขวา
  - 7 > 5  → อยู่ขวา
  - 8 > 5  → อยู่ขวา
  - 9 > 5  → อยู่ขวา
  - 1 < 5  → อยู่ซ้าย (สลับที่)
  
  ผลลัพธ์: [1] [5] [7, 8, 9, 10]
           ↑    ↑    ↑
         ซ้าย pivot ขวา

ขั้นตอนที่ 2: ทำซ้ำกับแต่ละส่วน
  ส่วนซ้าย: [1] → เรียงแล้ว
  ส่วนขวา: [7, 8, 9, 10]
    → เลือก pivot = 10
    → [7, 8, 9] [10]
    → ทำต่อไปจนเรียงเสร็จ

ผลลัพธ์: [1, 5, 7, 8, 9, 10]
        </pre>
        
        <h3 style="color: #e67e22;">🎲 การเลือก Pivot</h3>
        <ul>
            <li><b>ตัวสุดท้าย:</b> ง่ายที่สุด แต่อาจช้าถ้าข้อมูลเรียงอยู่แล้ว</li>
            <li><b>ตัวกลาง:</b> ดีกว่าในหลายกรณี</li>
            <li><b>สุ่ม:</b> หลีกเลี่ยง worst case ได้ดี</li>
            <li><b>Median of Three:</b> เลือกจาก 3 ตัว (แรก, กลาง, สุดท้าย)</li>
        </ul>
        
        <h3 style="color: #e67e22;">⚡ Complexity Analysis</h3>
        <ul>
            <li><b>Time Complexity:</b>
                <ul>
                    <li>Best Case: O(n log n) - pivot แบ่งครึ่งพอดี</li>
                    <li>Average Case: O(n log n)</li>
                    <li>Worst Case: O(n²) - pivot เลือกไม่ดี (เช่น ข้อมูลเรียงอยู่แล้ว)</li>
                </ul>
            </li>
            <li><b>Space Complexity:</b> O(log n) - สำหรับ recursion stack</li>
        </ul>
        
        <h3 style="color: #27ae60;">✅ จุดเด่น</h3>
        <ul>
            <li>เร็วที่สุดในหลายกรณี (In-place sorting)</li>
            <li>ใช้หน่วยความจำน้อย O(log n)</li>
            <li>เป็นที่นิยมใช้งานจริง (Python, Java ใช้ Quick Sort)</li>
            <li>ทำงานได้ดีกับ Cache</li>
        </ul>
        
        <h3 style="color: #e74c3c;">❌ จุดด้อย</h3>
        <ul>
            <li>Worst case อาจช้าเท่า O(n²)</li>
            <li>ไม่ใช่ Stable Sort</li>
            <li>ประสิทธิภาพขึ้นกับการเลือก pivot</li>
            <li>ซับซ้อนกว่า Bubble Sort</li>
        </ul>
        
        <h3 style="color: #9b59b6;">🎯 เหมาะสำหรับ</h3>
        <ul>
            <li>ข้อมูลขนาดใหญ่ที่ต้องการความเร็ว</li>
            <li>ข้อมูลที่สุ่มกระจาย</li>
            <li>ต้องการใช้หน่วยความจำน้อย</li>
            <li>การใช้งานจริงในระบบต่างๆ</li>
        </ul>
        """
        return self.create_text_widget(content)
    
    def create_comparison_tab(self):
        """สร้าง tab เปรียบเทียบอัลกอริทึม"""
        content = """
        <h2 style="color: #2c3e50;">📊 ตารางเปรียบเทียบอัลกอริทึม</h2>
        
        <table border="1" cellpadding="10" cellspacing="0" style="width: 100%; border-collapse: collapse; margin: 20px 0;">
            <tr style="background-color: #3498db; color: white;">
                <th>คุณสมบัติ</th>
                <th>Bubble Sort</th>
                <th>Merge Sort</th>
                <th>Quick Sort</th>
            </tr>
            <tr>
                <td><b>Time (Best)</b></td>
                <td>O(n)</td>
                <td>O(n log n)</td>
                <td>O(n log n)</td>
            </tr>
            <tr style="background-color: #ecf0f1;">
                <td><b>Time (Average)</b></td>
                <td>O(n²)</td>
                <td>O(n log n)</td>
                <td>O(n log n)</td>
            </tr>
            <tr>
                <td><b>Time (Worst)</b></td>
                <td>O(n²)</td>
                <td>O(n log n)</td>
                <td>O(n²)</td>
            </tr>
            <tr style="background-color: #ecf0f1;">
                <td><b>Space</b></td>
                <td>O(1)</td>
                <td>O(n)</td>
                <td>O(log n)</td>
            </tr>
            <tr>
                <td><b>Stable</b></td>
                <td>✅ ใช่</td>
                <td>✅ ใช่</td>
                <td>❌ ไม่ใช่</td>
            </tr>
            <tr style="background-color: #ecf0f1;">
                <td><b>In-place</b></td>
                <td>✅ ใช่</td>
                <td>❌ ไม่ใช่</td>
                <td>✅ ใช่</td>
            </tr>
            <tr>
                <td><b>ความยาก</b></td>
                <td>⭐ ง่าย</td>
                <td>⭐⭐⭐ ปานกลาง</td>
                <td>⭐⭐⭐ ปานกลาง</td>
            </tr>
            <tr style="background-color: #ecf0f1;">
                <td><b>ความเร็ว</b></td>
                <td>🐌 ช้า</td>
                <td>🚀 เร็ว</td>
                <td>🚀 เร็วที่สุด</td>
            </tr>
        </table>
        
        <h3 style="color: #e67e22;">📝 คำศัพท์</h3>
        <ul>
            <li><b>Stable Sort:</b> ลำดับของข้อมูลที่มีค่าเท่ากันจะไม่เปลี่ยน</li>
            <li><b>In-place:</b> ไม่ต้องใช้หน่วยความจำเพิ่มเติมมาก</li>
            <li><b>Time Complexity:</b> จำนวนขั้นตอนที่ต้องทำ</li>
            <li><b>Space Complexity:</b> หน่วยความจำที่ต้องใช้เพิ่มเติม</li>
        </ul>
        
        <h3 style="color: #27ae60;">🎯 แนะนำการเลือกใช้</h3>
        <ul>
            <li><b>ข้อมูลน้อย (< 50):</b> Bubble Sort หรือ Quick Sort</li>
            <li><b>ข้อมูลปานกลาง (50-1000):</b> Quick Sort</li>
            <li><b>ข้อมูลมาก (> 1000):</b> Merge Sort หรือ Quick Sort</li>
            <li><b>ต้องการ Stable:</b> Merge Sort หรือ Bubble Sort</li>
            <li><b>หน่วยความจำจำกัด:</b> Quick Sort หรือ Bubble Sort</li>
            <li><b>ต้องการความเร็วแน่นอน:</b> Merge Sort</li>
        </ul>
        
        <h3 style="color: #9b59b6;">💭 สรุป</h3>
        <p style="font-size: 14px; line-height: 1.6;">
        <b>Bubble Sort</b> เหมาะสำหรับการเรียนรู้และข้อมูลขนาดเล็ก แต่ช้ามากเมื่อข้อมูลมีจำนวนมาก<br><br>
        
        <b>Merge Sort</b> เร็วและมีประสิทธิภาพสูง เวลาทำงานคงที่ แต่ต้องใช้หน่วยความจำเพิ่มเติม<br><br>
        
        <b>Quick Sort</b> เร็วที่สุดในหลายกรณี ใช้หน่วยความจำน้อย แต่ worst case อาจช้า<br><br>
        
        <b>ในการใช้งานจริง:</b> ส่วนใหญ่จะใช้ Quick Sort หรือ Merge Sort เพราะมีประสิทธิภาพสูง 
        ส่วน Bubble Sort มักใช้เพื่อการเรียนรู้เท่านั้น
        </p>
        """
        return self.create_text_widget(content)
