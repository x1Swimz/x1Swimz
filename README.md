<p align="right">
  <strong>English</strong> · <a href="README.th.md">ภาษาไทย</a>
</p>

<a href="https://yurabio.com/Dataria">
  <img src="./assets/hero-avatar.svg" alt="dataria (พัศกณ) — Software &amp; Tool Dev, NPRU CS, Gaming &amp; Streaming, Video / AI (opens yurabio.com/Dataria)" width="100%" />
</a>

## About

I am **dataria** (พัศกณ), a Computer Science student at **Nakhon Pathom Rajabhat University (NPRU)** focused on local-first Windows tooling, live streaming, and AI video pipelines.

- **Software & Tooling** — Fast local-first utilities in Rust, Tauri 2, and TypeScript with zero telemetry.
- **Coursework** — Systems programming, tooling architecture, and applied software engineering at NPRU.
- **Gaming & Streaming** — Performance overlays, frame-pacing checks, and stream-ready workflows.
- **Video & AI** — RIFE frame interpolation, motion blur pipelines, and ONNX Runtime acceleration.

## Featured Project — X1T Hub

<a href="https://github.com/x1Swimz/x1t-hub">
  <img src="./assets/x1t-hub-showcase.svg" alt="X1T Hub v1.8.5 — 6 local-first modules for media downloads, TikTok FPS checks, frame-timing repair, overlay, motion blur, and frame interpolation (opens repository)" width="100%" />
</a>

[**X1T Hub**](https://github.com/x1Swimz/x1t-hub) (`v1.8.5`, MIT) is a local-first Windows x64 desktop suite built with **Tauri 2**, a **7-crate Rust workspace**, **Next.js 14** static export, and **ONNX Runtime** (`DirectML` / `TensorRT` / `CUDA` / `OpenVINO`).

| Module | Crate / UI | What it does |
| --- | --- | --- |
| **Universal Downloader** | `x1t-ud` | Video, audio, and photo queue across 15 sites. |
| **TikTok Checker** | `x1t-checker` | TikTok media download with FPS comparison. |
| **FPS Patcher Studio** | `x1t-fps` | Batch frame-timing and metadata repair, watch-folder, undo. |
| **X1T Overlay** | `OverlayTab` | PresentMon overlay with switchable profiles. |
| **Motion Blur** | `x1t-blur` | RIFE motion blur with scene-cut detection and shutter weighting. |
| **Smooth Frame** | `x1t-smooth` | 3-stage `Decode → Infer → Encode` with scene-cut detection. |

Shared types and Windows Job Objects live in `x1t-core`; CLI commands route through `x1t-cli`.

## Tech Stack & Workflow

<img src="./assets/stack.svg" alt="Tech stack across Systems &amp; Core (Rust, Tokio, Axum, windows-sys, Rayon), Desktop &amp; UI (Tauri 2, Next.js 14, React 18, TypeScript, Tailwind CSS), Video &amp; AI (ONNX Runtime, RIFE, DirectML / CUDA), and Gaming &amp; Tools (PresentMon, NSIS, Criterion)" width="100%" />

## Connect

All links in one place: **[yurabio.com/Dataria](https://yurabio.com/Dataria)**

<img src="./assets/footer.svg" alt="" width="100%" />
