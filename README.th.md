<p align="right">
  <a href="README.md">English</a> · <strong>ภาษาไทย</strong>
</p>

<a href="https://yurabio.com/Dataria">
  <img src="./assets/hero-avatar.svg" alt="dataria (พัศกณ) — พัฒนาซอฟต์แวร์และเครื่องมือ, นศ.วิทยาการคอมพิวเตอร์ NPRU, เกมและสตรีม, วิดีโอ / AI (เปิด yurabio.com/Dataria)" width="100%" />
</a>

## เกี่ยวกับ

สวัสดีครับ ผม **dataria** (พัศกณ) นักศึกษาสาขาวิทยาการคอมพิวเตอร์ **มหาวิทยาลัยราชภัฏนครปฐม (NPRU)** เน้นพัฒนาเครื่องมือเดสก์ท็อปแบบ local-first บน Windows ควบคู่กับงานเกม สตรีม และไปป์ไลน์วิดีโอ AI

- **พัฒนาซอฟต์แวร์และเครื่องมือ** — เครื่องมือบน Rust, Tauri 2 และ TypeScript ที่ทำงานบนเครื่องโดยตรง ไม่มี telemetry
- **ด้านการเรียน** — ระบบคอมพิวเตอร์ โครงสร้างเครื่องมือ และวิศวกรรมซอฟต์แวร์ประยุกต์ที่ NPRU
- **เกมและการสตรีม** — โอเวอร์เลย์วัดประสิทธิภาพ การตรวจเฟรมเพซ และเวิร์กโฟลว์สำหรับสตรีม
- **วิดีโอและ AI** — การแทรกเฟรมด้วย RIFE ไปป์ไลน์ motion blur และการเร่งความเร็วด้วย ONNX Runtime

## โปรเจกต์หลัก — X1T Hub

<a href="https://github.com/x1Swimz/x1t-hub">
  <img src="./assets/x1t-hub-showcase.svg" alt="X1T Hub v1.8.5 — 6 โมดูลทำงานบนเครื่องสำหรับดาวน์โหลดสื่อ ตรวจ FPS ของ TikTok ซ่อม timing เฟรม โอเวอร์เลย์ motion blur และแทรกเฟรม (เปิดคลังโค้ด)" width="100%" />
</a>

[**X1T Hub**](https://github.com/x1Swimz/x1t-hub) (`v1.8.5`, MIT) คือชุดเครื่องมือเดสก์ท็อปสำหรับ Windows x64 ที่ทำงานแบบ local-first พัฒนาด้วย **Tauri 2**, **Rust workspace 7 crates**, **Next.js 14** (static export) และ **ONNX Runtime** (`DirectML` / `TensorRT` / `CUDA` / `OpenVINO`)

| โมดูล | Crate / UI | หน้าที่หลัก |
| --- | --- | --- |
| **Universal Downloader** | `x1t-ud` | คิวดาวน์โหลดวิดีโอ เสียง และรูปจาก 15 เว็บไซต์ |
| **TikTok Checker** | `x1t-checker` | ดาวน์โหลดสื่อ TikTok พร้อมเทียบค่า FPS |
| **FPS Patcher Studio** | `x1t-fps` | ซ่อม timing เฟรมและ metadata แบบชุด พร้อม watch-folder และ undo |
| **X1T Overlay** | `OverlayTab` | โอเวอร์เลย์ PresentMon สลับโปรไฟล์ได้ |
| **Motion Blur** | `x1t-blur` | Motion blur ด้วย RIFE ตรวจฉากตัดและถ่วงน้ำหนักชัตเตอร์ |
| **Smooth Frame** | `x1t-smooth` | แทรกเฟรม `Decode → Infer → Encode` พร้อมตรวจฉากตัด |

ชนิดข้อมูลกลางและ Windows Job Objects อยู่ใน `x1t-core` ส่วนคำสั่ง CLI แยกอยู่ใน `x1t-cli`

## เทคโนโลยีและเวิร์กโฟลว์

<img src="./assets/stack.svg" alt="เทคโนโลยีหลัก: Systems &amp; Core (Rust, Tokio, Axum, windows-sys, Rayon), Desktop &amp; UI (Tauri 2, Next.js 14, React 18, TypeScript, Tailwind CSS), Video &amp; AI (ONNX Runtime, RIFE, DirectML / CUDA), และ Gaming &amp; Tools (PresentMon, NSIS, Criterion)" width="100%" />

## ช่องทางติดต่อ

รวมลิงก์ทั้งหมดไว้ที่: **[yurabio.com/Dataria](https://yurabio.com/Dataria)**

<img src="./assets/footer.svg" alt="" width="100%" />
