# 🖥️ FFZik Application

แอปพลิเคชัน Windows Form แบบสมบูรณ์ที่มีหน้าต่าง ปุ่มกด ComboBox และ Form Controls ต่างๆ แบบ Professional!

## ✨ คุณสมบัติ

### 📋 Main Tab
- **ComboBox** สำหรับเลือก Mode ต่างๆ
- **TextBox** สำหรับกรอกข้อมูล
- **File Browser** เลือกไฟล์ได้สะดวก
- **CheckBoxes** สำหรับตั้งค่า Options
- **Output Log** แสดงผลลัพธ์แบบ Real-time

### ⚙️ Settings Tab
- ตั้งค่า Priority (Low, Normal, High, Real-time)
- กำหนด Thread Count
- ตั้งค่า Timeout
- เปิด/ปิด Notifications
- Minimize to System Tray

### 🔧 Advanced Tab
- เลือก Processing Mode (Fast, Balanced, Precise)
- **Slider** สำหรับปรับ Performance Level
- **TextArea** สำหรับ Custom Commands

### 🎨 UI Features
- **Menu Bar** (File, Edit, Tools, Help)
- **Status Bar** แสดงสถานะปัจจุบัน
- **Tab System** จัดระเบียบฟีเจอร์
- **Windows-like Style** ดูเหมือน Native Windows App
- ปุ่ม Start, Stop, Close ที่ด้านล่าง

## 🚀 วิธีใช้งาน

### วิธีที่ 1: รันจาก Python (เหมาะสำหรับทดสอบ)

1. **ติดตั้ง Python 3.8+**
   - ดาวน์โหลดจาก https://www.python.org/downloads/
   - ✅ ติ๊กช่อง "Add Python to PATH"

2. **ติดตั้ง Libraries**
   ```bash
   pip install -r ffzik_requirements.txt
   ```

3. **รันแอป**
   ```bash
   python ffzik_app.py
   ```
   
   หรือดับเบิลคลิก `run_ffzik.bat`

### วิธีที่ 2: สร้างไฟล์ .exe (เหมาะสำหรับแจกจ่าย)

1. **วิธีอัตโนมัติ (แนะนำ)**
   - ดับเบิลคลิก `build_ffzik.bat`
   - รอประมาณ 3-5 นาที
   - ไฟล์ .exe จะอยู่ใน `dist/FFZik.exe`

2. **วิธีแมนนวล**
   ```bash
   # ติดตั้ง PyInstaller
   pip install pyinstaller
   
   # สร้าง .exe
   pyinstaller --onefile --windowed --name="FFZik" ffzik_app.py
   ```

## 🎯 การใช้งานแอป

### Main Tab - การทำงานหลัก

1. **เลือก Mode** จาก ComboBox
   - Mode 1, Mode 2, Mode 3, หรือ Custom Mode

2. **กรอกข้อมูล** ใน Input Text
   - ใส่ข้อความที่ต้องการประมวลผล

3. **เลือกไฟล์** (ถ้าต้องการ)
   - คลิก "Browse..." เพื่อเลือกไฟล์

4. **ตั้งค่า Options**
   - ติ๊กเลือก Options ที่ต้องการ

5. **กด Start** เพื่อเริ่มทำงาน
   - ดูผลลัพธ์ใน Output Log

### Settings Tab - การตั้งค่า

- **Priority**: กำหนดลำดับความสำคัญของ Process
- **Thread Count**: จำนวน Threads (1-16)
- **Timeout**: เวลาสูงสุดในการทำงาน
- **Display Options**: 
  - Show notifications
  - Minimize to tray
  - Start minimized

### Advanced Tab - ตั้งค่าขั้นสูง

- **Processing Mode**:
  - Fast Mode: ประมวลผลเร็ว แต่อาจไม่แม่นยำ
  - Balanced Mode: สมดุลระหว่างความเร็วและความแม่นยำ (แนะนำ)
  - Precise Mode: แม่นยำสูง แต่ช้ากว่า

- **Performance Level**: ปรับระดับประสิทธิภาพ 0-100%
- **Custom Commands**: ใส่คำสั่งพิเศษ (1 คำสั่งต่อบรรทัด)

## 📁 โครงสร้างไฟล์

```
FFZik_App/
├── ffzik_app.py              # ไฟล์โค้ดหลัก
├── ffzik_requirements.txt    # Dependencies
├── build_ffzik.bat          # Script สร้าง .exe
├── run_ffzik.bat            # Script รันแอป
├── README_FFZik.md          # คู่มือนี้
│
└── dist/                    # (สร้างหลังจาก build)
    └── FFZik.exe           # ไฟล์ .exe ที่พร้อมใช้งาน
```

## 🔧 การปรับแต่งแอป

### เปลี่ยนสีธีม

แก้ไขใน `init_ui()` method, section `setStyleSheet()`:

```python
# เปลี่ยนสีปุ่ม Start
QPushButton {
    background-color: #0078d7;  # เปลี่ยนเป็นสีที่ต้องการ
    color: white;
}
```

### เพิ่ม Tab ใหม่

```python
# ใน init_ui() method
tab4 = QWidget()
# ... สร้าง layout สำหรับ tab4 ...
tab_widget.addTab(tab4, "Tab Name")
```

### เพิ่ม Menu Actions

```python
# ใน init_ui() method
from PyQt5.QtWidgets import QAction

open_action = QAction('&Open', self)
open_action.setShortcut('Ctrl+O')
open_action.triggered.connect(self.open_file)
file_menu.addAction(open_action)
```

### เพิ่มไอคอนให้แอป

1. หาไฟล์ .ico ที่ชอบ
2. แก้ไขคำสั่ง build:
   ```bash
   pyinstaller --onefile --windowed --name="FFZik" --icon=myicon.ico ffzik_app.py
   ```

## 🎨 ตัวอย่างการใช้งานจริง

### ตัวอย่างที่ 1: File Processor
```python
def on_start(self):
    file_path = self.file_path.text()
    if file_path and os.path.exists(file_path):
        # ประมวลผลไฟล์
        with open(file_path, 'r') as f:
            content = f.read()
            self.log_output(f"Processing {len(content)} characters...")
```

### ตัวอย่างที่ 2: Batch Processing
```python
def process_files(self):
    mode = self.mode_combo.currentText()
    files = self.get_selected_files()
    
    for file in files:
        self.log_output(f"Processing: {file}")
        # ประมวลผลตาม mode
```

## 💡 Tips & Tricks

### ทำให้แอปเปิดเร็วขึ้น
- ใช้ `--onedir` แทน `--onefile` (ไฟล์จะมีหลายไฟล์ แต่เปิดเร็วกว่า)
  ```bash
  pyinstaller --windowed --name="FFZik" ffzik_app.py
  ```

### ลดขนาดไฟล์ .exe
- ใช้ UPX compression:
  ```bash
  pyinstaller --onefile --windowed --upx-dir=./upx ffzik_app.py
  ```

### Debug แอป
- รันแบบไม่ใช้ `--windowed` เพื่อเห็น Console output:
  ```bash
  pyinstaller --onefile ffzik_app.py
  ```

## ⚠️ แก้ปัญหาที่พบบ่อย

### แอปไม่เปิด
1. ตรวจสอบว่าติดตั้ง Python แล้ว
2. รัน Command Prompt as Administrator
3. ติดตั้ง dependencies ใหม่:
   ```bash
   pip uninstall PyQt5 -y
   pip install PyQt5
   ```

### Antivirus บล็อกไฟล์ .exe
- เพิ่ม Exception ใน Antivirus
- หรือใช้ Code Signing Certificate (สำหรับการแจกจ่ายจริงจัง)

### ไฟล์ .exe ขนาดใหญ่มาก (>50MB)
- ปกติแล้วจะใหญ่ประมาณ 20-30 MB
- ใช้ `--onedir` แทนถ้าต้องการเปิดเร็ว
- หรือใช้ UPX compression

### แอปเปิดแล้วปิดทันที
- ลองรันด้วย `python ffzik_app.py` เพื่อดู error
- ตรวจสอบว่ามี PyQt5 ติดตั้งถูกต้อง

## 🚀 Advanced: เปลี่ยนเป็น Web App

ถ้าต้องการทำเป็น Web Application แทน Desktop:

```python
# ใช้ Flask + Bootstrap หรือ Electron
# หรือแปลงโค้ดไปใช้ Eel (Python + HTML/JS)
```

## 📚 Resources

- **PyQt5 Documentation**: https://www.riverbankcomputing.com/static/Docs/PyQt5/
- **Python Tutorial**: https://docs.python.org/3/tutorial/
- **PyInstaller Manual**: https://pyinstaller.org/en/stable/

## 🤝 การขยายความสามารถ

แอปนี้สามารถต่อยอดได้เป็น:
- ✅ File converter
- ✅ Batch processor
- ✅ Automation tool
- ✅ Data analyzer
- ✅ Configuration manager
- ✅ System monitor

## 📝 License

Free to use, modify, and distribute สำหรับการเรียนรู้และพัฒนา

---

**สร้างด้วย Python 3 + PyQt5 | Windows-style GUI Application**

หากมีคำถามหรือต้องการความช่วยเหลือ สามารถถามได้เลยครับ! 🙋‍♂️
