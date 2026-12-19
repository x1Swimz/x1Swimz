<p align="right">
  <a href="README.md">English</a> · <strong>ภาษาไทย</strong>
</p>

<a href="https://yurabio.com/Dataria">
  <img src="./assets/hero-avatar.svg" alt="dataria — พัศกณ แบนเนอร์โปรไฟล์ GitHub" width="100%" />
</a>

## เกี่ยวกับ

สวัสดีครับ ผม **dataria** (พัศกณ) นักศึกษาสาขาวิทยาการคอมพิวเตอร์ **มหาวิทยาลัยราชภัฏนครปฐม (NPRU)** พัฒนาเครื่องมือเดสก์ท็อปที่ทำงานบนเครื่องผู้ใช้โดยตรง ควบคู่กับการเล่นเกม ไลฟ์สตรีม และเวิร์กโฟลว์ตัดต่อวิดีโอร่วมกับ AI

- **พัฒนาซอฟต์แวร์และเครื่องมือ** — เครื่องมือบน Rust, Tauri 2 และ TypeScript ที่เน้นการทำงานบนเครื่อง (local-first) และไม่มีการเก็บ telemetry
- **นักศึกษาวิทยาการคอมพิวเตอร์ @ NPRU** — ศึกษาด้านวิศวกรรมซอฟต์แวร์ โครงสร้างระบบ และการพัฒนาโปรแกรมใช้งานจริง
- **เกมและการสตรีม** — โอเวอร์เลย์วัดประสิทธิภาพ การตรวจสอบเฟรมเรต และเวิร์กโฟลว์สำหรับสตรีมเมอร์
- **ตัดต่อวิดีโอและ AI** — การแทรกเฟรมด้วย RIFE การสร้าง motion blur และเร่งความเร็วผ่าน ONNX Runtime

## โปรเจกต์หลัก — X1T Hub

<a href="https://github.com/x1Swimz/x1t-hub">
  <img src="./assets/x1t-hub-showcase.svg" alt="X1T Hub v1.8.5 โปรเจกต์หลัก" width="100%" />
</a>

[**X1T Hub**](https://github.com/x1Swimz/x1t-hub) (`v1.8.5`, MIT) คือชุดเครื่องมือเดสก์ท็อปสำหรับ Windows x64 ที่ทำงานแบบ local-first พัฒนาด้วย **Tauri 2**, **Rust workspace 7 crates**, **Next.js 14** (static export) และ **ONNX Runtime** (`DirectML` / `TensorRT` / `CUDA` / `OpenVINO`)

| โมดูล | Crate / UI | หน้าที่หลัก |
| --- | --- | --- |
| **Universal Downloader** | `x1t-ud` | จัดคิวดาวน์โหลดวิดีโอ เสียง และรูปภาพจาก 15 เว็บไซต์ |
| **TikTok Checker** | `x1t-checker` | ตรวจสอบและดาวน์โหลดสื่อ TikTok พร้อมเปรียบเทียบค่า FPS |
| **FPS Patcher Studio** | `x1t-fps` | ตรวจสอบ ซ่อมแซม และแพตช์ timing/metadata ของเฟรมแบบชุด พร้อม watch-folder และ undo history |
| **X1T Overlay** | `OverlayTab` | โอเวอร์เลย์แสดงประสิทธิภาพด้วย PresentMon พร้อมสลับโปรไฟล์ได้ |
| **Motion Blur** | `x1t-blur` | ไปป์ไลน์ motion blur ด้วย RIFE พร้อมตรวจจับฉากตัดและสะสมค่าน้ำหนักชัตเตอร์ |
| **Smooth Frame** | `x1t-smooth` | ไปป์ไลน์แทรกเฟรม 3 ขั้นตอน (`Decode -> Infer -> Encode`) พร้อมตรวจจับฉากตัด |

ส่วนแกนกลางและ CLI แยกอยู่ใน `x1t-core` (shared types และ Windows Job Objects) กับ `x1t-cli`

## เทคโนโลยีและเวิร์กโฟลว์

<img src="./assets/stack.svg" alt="เทคโนโลยีและเวิร์กโฟลว์" width="100%" />

## ช่องทางติดต่อ

รวมลิงก์ทั้งหมดไว้ที่: **[yurabio.com/Dataria](https://yurabio.com/Dataria)**

<img src="./assets/footer.svg" alt="dataria Profile Footer" width="100%" />
