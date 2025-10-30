import sys
import random
import time
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QSpinBox, 
                             QGroupBox, QTextEdit, QFrame, QDialog, QTabWidget,
                             QScrollArea)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPainter, QColor, QPen, QFont


class SortVisualizer(QWidget):
    """
    คลาสสำหรับแสดง Visualization ของการเรียงลำดับข้อมูล
    
    Attributes:
        data (list): ข้อมูลที่จะแสดงเป็นแท่งกราฟ
        current_indices (list): ตำแหน่งที่กำลังเปรียบเทียบ (แสดงเป็นสีแดง)
        sorted_indices (list): ตำแหน่งที่เรียงเสร็จแล้ว (แสดงเป็นสีเขียว)
        algorithm_name (str): ชื่ออัลกอริทึมที่แสดง
    """
    
    def __init__(self):
        """
        สร้าง SortVisualizer widget
        กำหนดค่าเริ่มต้นให้กับตัวแปรทั้งหมด
        """
        super().__init__()
        self.data = []
        self.current_indices = []
        self.sorted_indices = []
        self.algorithm_name = ""
        
    def set_data(self, data, algorithm_name):
        """
        ตั้งค่าข้อมูลใหม่และชื่ออัลกอริทึม
        
        Args:
            data (list): ข้อมูลที่จะแสดง
            algorithm_name (str): ชื่ออัลกอริทึม
        """
        self.data = data.copy()
        self.algorithm_name = algorithm_name
        self.current_indices = []
        self.sorted_indices = []
        self.update()
        
    def highlight(self, indices, sorted_indices=None):
        """
        ไฮไลท์ตำแหน่งที่กำลังทำงาน
        
        Args:
            indices (list): ตำแหน่งที่กำลังเปรียบเทียบ
            sorted_indices (list, optional): ตำแหน่งที่เรียงเสร็จแล้ว
        """
        self.current_indices = indices if indices else []
        if sorted_indices:
            self.sorted_indices = sorted_indices
        self.update()
        
    def paintEvent(self, event):
        """
        วาดกราฟแท่งแสดงข้อมูล
        - แท่งสีน้ำเงิน: ข้อมูลที่ยังไม่เรียง
        - แท่งสีแดง: ข้อมูลที่กำลังเปรียบเทียบ
        - แท่งสีเขียว: ข้อมูลที่เรียงเสร็จแล้ว
        
        Args:
            event: QPaintEvent object
        """
        if not self.data:
            return
            
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        width = self.width()
        height = self.height()
        
        # พื้นหลัง
        painter.fillRect(0, 0, width, height, QColor(250, 250, 250))
        
        # วาดชื่ออัลกอริทึม
        font = QFont("Arial", 14, QFont.Weight.Bold)
        painter.setFont(font)
        painter.setPen(QPen(QColor(50, 50, 50)))
        painter.drawText(10, 25, self.algorithm_name)
        
        bar_width = width / len(self.data)
        max_value = max(self.data) if self.data else 1
        
        for i, value in enumerate(self.data):
            bar_height = (value / max_value) * (height - 50)
            x = i * bar_width
            y = height - bar_height
            
            # เลือกสี
            if i in self.sorted_indices:
                color = QColor(46, 204, 113)  # เขียว - เรียงเสร็จแล้ว
            elif i in self.current_indices:
                color = QColor(231, 76, 60)  # แดง - กำลังเปรียบเทียบ
            else:
                color = QColor(52, 152, 219)  # น้ำเงิน - ยังไม่เรียง
                
            painter.fillRect(int(x + 1), int(y), int(bar_width - 2), int(bar_height), color)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🔢 Sorting Algorithm Visualization")
        self.setGeometry(50, 50, 1400, 800)
        
        # ข้อมูลสำหรับ sorting
        self.original_data = []
        self.sorting_active = False
        self.stop_requested = False
        self.paused = False
        
        # ติดตามสถานะการทำงานของแต่ละอัลกอริทึม
        self.bubble_finished = False
        self.merge_finished = False
        self.quick_finished = False
        
        # Timer references สำหรับหยุดการทำงาน
        self.bubble_timer = None
        self.merge_timer = None
        self.quick_timer = None
        
        # สร้าง central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        central_widget.setStyleSheet("background-color: #ecf0f1;")
        
        # Main layout
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_label = QLabel("🎯 Sorting Algorithm Visualization")
        header_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_label.setStyleSheet("""
            color: #2c3e50;
            padding: 15px;
            background-color: white;
            border-radius: 10px;
            border: 2px solid #3498db;
        """)
        main_layout.addWidget(header_label)
        
        # Control panel
        control_group = QGroupBox("⚙️ การควบคุม")
        control_group.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        control_group.setStyleSheet("""
            QGroupBox {
                background-color: white;
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
                font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 5px;
            }
        """)
        control_layout = QHBoxLayout()
        control_group.setLayout(control_layout)
        
        # จำนวนข้อมูล
        size_label = QLabel("📊 จำนวนข้อมูล:")
        size_label.setFont(QFont("Arial", 11))
        control_layout.addWidget(size_label)
        
        self.size_spinbox = QSpinBox()
        self.size_spinbox.setRange(10, 500)
        self.size_spinbox.setValue(50)
        self.size_spinbox.setFont(QFont("Arial", 11))
        self.size_spinbox.setStyleSheet("""
            QSpinBox {
                padding: 5px;
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                background-color: white;
            }
            QSpinBox:focus {
                border: 2px solid #3498db;
            }
        """)
        control_layout.addWidget(self.size_spinbox)
        
        # ปุ่มสร้างข้อมูลใหม่
        self.generate_btn = QPushButton("🔄 สร้างข้อมูลใหม่")
        self.generate_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.generate_btn.clicked.connect(self.generate_data)
        self.generate_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
        """)
        control_layout.addWidget(self.generate_btn)
        
        # ปุ่มเริ่ม sorting
        self.start_btn = QPushButton("▶️ เริ่มเรียงข้อมูล")
        self.start_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.start_btn.clicked.connect(self.start_sorting)
        self.start_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #229954;
            }
            QPushButton:pressed {
                background-color: #1e8449;
            }
            QPushButton:disabled {
                background-color: #95a5a6;
            }
        """)
        control_layout.addWidget(self.start_btn)
        
        # ปุ่ม Pause/Resume
        self.pause_btn = QPushButton("⏸️ หยุดชั่วคราว")
        self.pause_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.pause_btn.clicked.connect(self.toggle_pause)
        self.pause_btn.setEnabled(False)
        self.pause_btn.setStyleSheet("""
            QPushButton {
                background-color: #f39c12;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #e67e22;
            }
            QPushButton:pressed {
                background-color: #d68910;
            }
            QPushButton:disabled {
                background-color: #95a5a6;
            }
        """)
        control_layout.addWidget(self.pause_btn)
        
        # ปุ่มหยุด sorting
        self.stop_btn = QPushButton("⏹️ หยุดการทำงาน")
        self.stop_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.stop_btn.clicked.connect(self.stop_sorting)
        self.stop_btn.setEnabled(False)
        self.stop_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
            QPushButton:pressed {
                background-color: #a93226;
            }
            QPushButton:disabled {
                background-color: #95a5a6;
            }
        """)
        control_layout.addWidget(self.stop_btn)
        
        # ปุ่มดูคำอธิบาย
        self.info_btn = QPushButton("📚 คำอธิบายอัลกอริทึม")
        self.info_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.info_btn.clicked.connect(self.show_algorithm_info)
        self.info_btn.setStyleSheet("""
            QPushButton {
                background-color: #9b59b6;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #8e44ad;
            }
            QPushButton:pressed {
                background-color: #7d3c98;
            }
        """)
        control_layout.addWidget(self.info_btn)
        
        control_layout.addStretch()
        main_layout.addWidget(control_group)
        
        # Visualizers layout
        viz_layout = QHBoxLayout()
        viz_layout.setSpacing(15)
        
        # Bubble Sort
        bubble_group = self.create_algo_group(
            "Bubble Sort",
            "เปรียบเทียบคู่ติดกันและสลับที่",
            "Time: O(n²) | Space: O(1)"
        )
        self.bubble_viz = SortVisualizer()
        self.bubble_viz.setMinimumHeight(300)
        self.bubble_time_label = QLabel("⏱️ เวลา: - | 🔄 เปรียบเทียบ: -")
        self.bubble_time_label.setFont(QFont("Arial", 10))
        self.bubble_time_label.setStyleSheet("padding: 5px; color: #2c3e50;")
        bubble_group.layout().addWidget(self.bubble_viz)
        bubble_group.layout().addWidget(self.bubble_time_label)
        viz_layout.addWidget(bubble_group)
        
        # Merge Sort
        merge_group = self.create_algo_group(
            "Merge Sort",
            "แบ่งครึ่งและรวมอย่างเรียงลำดับ",
            "Time: O(n log n) | Space: O(n)"
        )
        self.merge_viz = SortVisualizer()
        self.merge_viz.setMinimumHeight(300)
        self.merge_time_label = QLabel("⏱️ เวลา: - | 🔄 เปรียบเทียบ: -")
        self.merge_time_label.setFont(QFont("Arial", 10))
        self.merge_time_label.setStyleSheet("padding: 5px; color: #2c3e50;")
        merge_group.layout().addWidget(self.merge_viz)
        merge_group.layout().addWidget(self.merge_time_label)
        viz_layout.addWidget(merge_group)
        
        # Quick Sort
        quick_group = self.create_algo_group(
            "Quick Sort",
            "เลือก pivot และแบ่งกลุ่มซ้าย-ขวา",
            "Time: O(n log n) | Space: O(log n)"
        )
        self.quick_viz = SortVisualizer()
        self.quick_viz.setMinimumHeight(300)
        self.quick_time_label = QLabel("⏱️ เวลา: - | 🔄 เปรียบเทียบ: -")
        self.quick_time_label.setFont(QFont("Arial", 10))
        self.quick_time_label.setStyleSheet("padding: 5px; color: #2c3e50;")
        quick_group.layout().addWidget(self.quick_viz)
        quick_group.layout().addWidget(self.quick_time_label)
        viz_layout.addWidget(quick_group)
        
        main_layout.addLayout(viz_layout)
        
        # Legend
        legend_group = QGroupBox("📖 คำอธิบายสี")
        legend_group.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        legend_group.setStyleSheet("""
            QGroupBox {
                background-color: white;
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
            }
        """)
        legend_layout = QHBoxLayout()
        legend_group.setLayout(legend_layout)
        
        legend_items = [
            ("🔵", "ยังไม่เรียง", "#3498db"),
            ("🔴", "กำลังเปรียบเทียบ", "#e74c3c"),
            ("🟢", "เรียงเสร็จแล้ว", "#2ecc71")
        ]
        
        for emoji, text, color in legend_items:
            label = QLabel(f"{emoji} {text}")
            label.setFont(QFont("Arial", 10))
            label.setStyleSheet(f"color: {color}; padding: 5px;")
            legend_layout.addWidget(label)
        
        legend_layout.addStretch()
        main_layout.addWidget(legend_group)
        
        # Footer
        footer_label = QLabel("👨‍💻 Created by: Jack_iT | � Emaili: Sitthidet.SR@gmail.com | 🐙 GitHub: Sitthidet-SR | 🎓 Project: Sorting Algorithm Visualization")
        footer_label.setFont(QFont("Arial", 9))
        footer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer_label.setStyleSheet("""
            color: #7f8c8d;
            padding: 10px;
            background-color: white;
            border-radius: 5px;
        """)
        main_layout.addWidget(footer_label)
        
        # สร้างข้อมูลเริ่มต้น
        self.generate_data()
    
    def create_algo_group(self, title, description, complexity):
        """
        สร้าง GroupBox สำหรับแสดงอัลกอริทึมแต่ละตัว
        
        Args:
            title (str): ชื่ออัลกอริทึม
            description (str): คำอธิบายสั้นๆ
            complexity (str): Time & Space Complexity
            
        Returns:
            QGroupBox: GroupBox ที่มี styling และ layout พร้อมใช้งาน
        """
        group = QGroupBox(f"📌 {title}")
        group.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        group.setStyleSheet("""
            QGroupBox {
                background-color: white;
                border: 2px solid #3498db;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #2c3e50;
            }
        """)
        
        layout = QVBoxLayout()
        group.setLayout(layout)
        
        desc_label = QLabel(f"💡 {description}")
        desc_label.setFont(QFont("Arial", 9))
        desc_label.setStyleSheet("color: #7f8c8d; padding: 2px;")
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)
        
        complexity_label = QLabel(f"⚡ {complexity}")
        complexity_label.setFont(QFont("Arial", 9))
        complexity_label.setStyleSheet("color: #e67e22; padding: 2px;")
        layout.addWidget(complexity_label)
        
        return group
        
    def generate_data(self):
        """
        สร้างข้อมูลสุ่มใหม่สำหรับการเรียงลำดับ
        
        ฟังก์ชันนี้จะ:
        1. ตรวจสอบว่ากำลัง sorting อยู่หรือไม่
        2. สร้างข้อมูลสุ่มตามจำนวนที่กำหนด (10-100)
        3. ส่งข้อมูลไปยัง visualizer ทั้ง 3 ตัว
        4. รีเซ็ตค่าเวลาและจำนวนการเปรียบเทียบ
        """
        if self.sorting_active:
            return
        size = self.size_spinbox.value()
        self.original_data = [random.randint(10, 100) for _ in range(size)]
        
        self.bubble_viz.set_data(self.original_data, "Bubble Sort")
        self.merge_viz.set_data(self.original_data, "Merge Sort")
        self.quick_viz.set_data(self.original_data, "Quick Sort")
        
        self.bubble_time_label.setText("⏱️ เวลา: - | 🔄 เปรียบเทียบ: -")
        self.merge_time_label.setText("⏱️ เวลา: - | 🔄 เปรียบเทียบ: -")
        self.quick_time_label.setText("⏱️ เวลา: - | 🔄 เปรียบเทียบ: -")
    
    def check_all_finished(self):
        """ตรวจสอบว่าทุกอัลกอริทึมทำงานเสร็จหรือยัง"""
        if self.bubble_finished and self.merge_finished and self.quick_finished:
            self.sorting_active = False
            self.start_btn.setEnabled(True)
            self.generate_btn.setEnabled(True)
            self.pause_btn.setEnabled(False)
            self.stop_btn.setEnabled(False)
    
    def show_algorithm_info(self):
        """แสดงหน้าต่างคำอธิบายอัลกอริทึม"""
        from algorithm_info import AlgorithmInfoDialog
        dialog = AlgorithmInfoDialog(self)
        dialog.exec()
    
    def toggle_pause(self):
        """สลับระหว่าง Pause และ Resume"""
        self.paused = not self.paused
        if self.paused:
            self.pause_btn.setText("▶️ ทำต่อ")
            self.pause_btn.setStyleSheet("""
                QPushButton {
                    background-color: #27ae60;
                    color: white;
                    padding: 8px 20px;
                    border: none;
                    border-radius: 5px;
                }
                QPushButton:hover {
                    background-color: #229954;
                }
                QPushButton:pressed {
                    background-color: #1e8449;
                }
            """)
        else:
            self.pause_btn.setText("⏸️ หยุดชั่วคราว")
            self.pause_btn.setStyleSheet("""
                QPushButton {
                    background-color: #f39c12;
                    color: white;
                    padding: 8px 20px;
                    border: none;
                    border-radius: 5px;
                }
                QPushButton:hover {
                    background-color: #e67e22;
                }
                QPushButton:pressed {
                    background-color: #d68910;
                }
            """)
    
    def stop_sorting(self):
        """หยุดการเรียงลำดับทั้งหมด"""
        self.stop_requested = True
        self.paused = False
        self.sorting_active = False
        self.start_btn.setEnabled(True)
        self.generate_btn.setEnabled(True)
        self.pause_btn.setEnabled(False)
        self.stop_btn.setEnabled(False)
        self.pause_btn.setText("⏸️ หยุดชั่วคราว")
        
    def start_sorting(self):
        """
        เริ่มการเรียงลำดับทั้ง 3 อัลกอริทึมพร้อมกัน
        
        ฟังก์ชันนี้จะ:
        1. ตรวจสอบว่ากำลัง sorting อยู่หรือไม่
        2. ปิดการใช้งานปุ่มต่างๆ ระหว่าง sorting
        3. เรียกใช้ฟังก์ชัน sorting ทั้ง 3 แบบแบบ asynchronous
        """
        if self.sorting_active:
            return
            
        self.sorting_active = True
        self.stop_requested = False
        self.paused = False
        
        # รีเซ็ตสถานะการทำงาน
        self.bubble_finished = False
        self.merge_finished = False
        self.quick_finished = False
        
        self.start_btn.setEnabled(False)
        self.generate_btn.setEnabled(False)
        self.pause_btn.setEnabled(True)
        self.stop_btn.setEnabled(True)
        
        # เริ่ม sorting แต่ละแบบ
        self.bubble_sort_async()
        self.merge_sort_async()
        self.quick_sort_async()
        
    def bubble_sort_async(self):
        """
        Bubble Sort Algorithm (แบบ Asynchronous)
        
        หลักการทำงาน:
        1. เปรียบเทียบคู่ติดกัน (i, i+1)
        2. ถ้าตัวหน้ามากกว่าตัวหลัง ให้สลับที่
        3. ทำซ้ำจนกว่าข้อมูลจะเรียงลำดับ
        
        Time Complexity: O(n²)
        Space Complexity: O(1)
        
        จุดเด่น:
        - เข้าใจง่าย เหมาะสำหรับการเรียนรู้
        - ไม่ต้องใช้หน่วยความจำเพิ่มเติม
        
        จุดด้อย:
        - ช้ามากเมื่อข้อมูลมีจำนวนมาก
        - ไม่เหมาะสำหรับข้อมูลขนาดใหญ่
        """
        data = self.original_data.copy()
        n = len(data)
        step = [0]
        comparisons = [0]
        start_time = [time.time()]
        pause_time = [0]
        
        def next_step():
            # ตรวจสอบว่าถูกหยุดหรือไม่
            if self.stop_requested:
                self.bubble_time_label.setText("⏹️ หยุดการทำงาน")
                return
            
            # ตรวจสอบว่า pause หรือไม่
            if self.paused:
                if pause_time[0] == 0:
                    pause_time[0] = time.time()
                QTimer.singleShot(100, next_step)
                return
            elif pause_time[0] > 0:
                # Resume: ปรับเวลาเริ่มต้น
                start_time[0] += (time.time() - pause_time[0])
                pause_time[0] = 0
            
            i = step[0] // n
            j = step[0] % n
            
            if i >= n - 1:
                self.bubble_viz.highlight([], list(range(n)))
                elapsed = time.time() - start_time[0]
                self.bubble_time_label.setText(f"⏱️ เวลา: {elapsed:.4f}s | 🔄 เปรียบเทียบ: {comparisons[0]:,} ครั้ง")
                self.bubble_finished = True
                self.check_all_finished()
                return
                
            if j < n - i - 1:
                comparisons[0] += 1
                if data[j] > data[j + 1]:
                    data[j], data[j + 1] = data[j + 1], data[j]
                self.bubble_viz.set_data(data, "Bubble Sort")
                self.bubble_viz.highlight([j, j + 1], list(range(n - i, n)))
                
            step[0] += 1
            QTimer.singleShot(10, next_step)
            
        next_step()
        
    def merge_sort_async(self):
        """
        Merge Sort Algorithm (แบบ Asynchronous)
        
        หลักการทำงาน:
        1. แบ่งข้อมูลออกเป็น 2 ส่วนเท่าๆ กัน (Divide)
        2. เรียงลำดับแต่ละส่วนแยกกัน (Conquer)
        3. รวมข้อมูลที่เรียงแล้วเข้าด้วยกัน (Merge)
        
        Time Complexity: O(n log n)
        Space Complexity: O(n)
        
        จุดเด่น:
        - เร็วและมีประสิทธิภาพสูง
        - เวลาทำงานคงที่ไม่ว่าข้อมูลจะเรียงอย่างไร
        - เหมาะสำหรับข้อมูลขนาดใหญ่
        
        จุดด้อย:
        - ต้องใช้หน่วยความจำเพิ่มเติม O(n)
        - ซับซ้อนกว่า Bubble Sort
        """
        data = self.original_data.copy()
        comparisons = [0]
        start_time = [time.time()]
        pause_time = [0]
        steps = []
        
        def merge_sort(arr, left, right):
            """แบ่งข้อมูลออกเป็นส่วนย่อยๆ"""
            if left < right:
                mid = (left + right) // 2
                merge_sort(arr, left, mid)
                merge_sort(arr, mid + 1, right)
                merge(arr, left, mid, right)
                
        def merge(arr, left, mid, right):
            """รวมข้อมูลที่เรียงแล้วเข้าด้วยกัน"""
            left_arr = arr[left:mid + 1]
            right_arr = arr[mid + 1:right + 1]
            
            i = j = 0
            k = left
            
            while i < len(left_arr) and j < len(right_arr):
                comparisons[0] += 1
                steps.append((arr.copy(), [left + i, mid + 1 + j]))
                if left_arr[i] <= right_arr[j]:
                    arr[k] = left_arr[i]
                    i += 1
                else:
                    arr[k] = right_arr[j]
                    j += 1
                k += 1
                
            while i < len(left_arr):
                arr[k] = left_arr[i]
                i += 1
                k += 1
                
            while j < len(right_arr):
                arr[k] = right_arr[j]
                j += 1
                k += 1
                
        merge_sort(data, 0, len(data) - 1)
        steps.append((data.copy(), []))
        
        step_index = [0]
        
        def next_step():
            # ตรวจสอบว่าถูกหยุดหรือไม่
            if self.stop_requested:
                self.merge_time_label.setText("⏹️ หยุดการทำงาน")
                return
            
            # ตรวจสอบว่า pause หรือไม่
            if self.paused:
                if pause_time[0] == 0:
                    pause_time[0] = time.time()
                QTimer.singleShot(100, next_step)
                return
            elif pause_time[0] > 0:
                # Resume: ปรับเวลาเริ่มต้น
                start_time[0] += (time.time() - pause_time[0])
                pause_time[0] = 0
            
            if step_index[0] >= len(steps):
                self.merge_viz.highlight([], list(range(len(data))))
                elapsed = time.time() - start_time[0]
                self.merge_time_label.setText(f"⏱️ เวลา: {elapsed:.4f}s | 🔄 เปรียบเทียบ: {comparisons[0]:,} ครั้ง")
                self.merge_finished = True
                self.check_all_finished()
                return
                
            arr, indices = steps[step_index[0]]
            self.merge_viz.set_data(arr, "Merge Sort")
            self.merge_viz.highlight(indices)
            step_index[0] += 1
            QTimer.singleShot(10, next_step)
            
        next_step()
        
    def quick_sort_async(self):
        """
        Quick Sort Algorithm (แบบ Asynchronous)
        
        หลักการทำงาน:
        1. เลือก pivot (ตัวอ้างอิง) จากข้อมูล
        2. แบ่งข้อมูลเป็น 2 กลุ่ม:
           - กลุ่มซ้าย: ค่าน้อยกว่า pivot
           - กลุ่มขวา: ค่ามากกว่า pivot
        3. ทำซ้ำกับแต่ละกลุ่มจนเรียงเสร็จ
        
        Time Complexity: 
        - Average: O(n log n)
        - Worst: O(n²) เมื่อ pivot ไม่ดี
        
        Space Complexity: O(log n)
        
        จุดเด่น:
        - เร็วที่สุดในหลายกรณี
        - ใช้หน่วยความจำน้อย
        - เป็นที่นิยมใช้งานจริง
        
        จุดด้อย:
        - ประสิทธิภาพขึ้นกับการเลือก pivot
        - Worst case อาจช้าเท่า O(n²)
        """
        data = self.original_data.copy()
        comparisons = [0]
        start_time = [time.time()]
        pause_time = [0]
        steps = []
        
        def quick_sort(arr, low, high):
            """เรียงลำดับด้วย Quick Sort"""
            if low < high:
                pi = partition(arr, low, high)
                quick_sort(arr, low, pi - 1)
                quick_sort(arr, pi + 1, high)
                
        def partition(arr, low, high):
            """แบ่งข้อมูลตาม pivot"""
            pivot = arr[high]
            i = low - 1
            
            for j in range(low, high):
                comparisons[0] += 1
                steps.append((arr.copy(), [j, high]))
                if arr[j] < pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    steps.append((arr.copy(), [i, j]))
                    
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            steps.append((arr.copy(), [i + 1, high]))
            return i + 1
            
        quick_sort(data, 0, len(data) - 1)
        steps.append((data.copy(), []))
        
        step_index = [0]
        
        def next_step():
            # ตรวจสอบว่าถูกหยุดหรือไม่
            if self.stop_requested:
                self.quick_time_label.setText("⏹️ หยุดการทำงาน")
                return
            
            # ตรวจสอบว่า pause หรือไม่
            if self.paused:
                if pause_time[0] == 0:
                    pause_time[0] = time.time()
                QTimer.singleShot(100, next_step)
                return
            elif pause_time[0] > 0:
                # Resume: ปรับเวลาเริ่มต้น
                start_time[0] += (time.time() - pause_time[0])
                pause_time[0] = 0
            
            if step_index[0] >= len(steps):
                self.quick_viz.highlight([], list(range(len(data))))
                elapsed = time.time() - start_time[0]
                self.quick_time_label.setText(f"⏱️ เวลา: {elapsed:.4f}s | 🔄 เปรียบเทียบ: {comparisons[0]:,} ครั้ง")
                self.quick_finished = True
                self.check_all_finished()
                return
                
            arr, indices = steps[step_index[0]]
            self.quick_viz.set_data(arr, "Quick Sort")
            self.quick_viz.highlight(indices)
            step_index[0] += 1
            QTimer.singleShot(10, next_step)
            
        next_step()


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
