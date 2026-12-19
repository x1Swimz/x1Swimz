<p align="right">
  <strong>English</strong> · <a href="README.th.md">ภาษาไทย</a>
</p>

<a href="https://yurabio.com/Dataria">
  <img src="./assets/hero-avatar.svg" alt="dataria — พัศกณ GitHub Profile Banner" width="100%" />
</a>

## About

I am **dataria** (พัศกณ), a Computer Science student at **Nakhon Pathom Rajabhat University (NPRU)**. I build local-first desktop utilities, stream games, and experiment with video processing and AI pipelines.

- **Software & Tool Development** — Rust, Tauri 2, and TypeScript utilities focused on fast local execution with zero telemetry.
- **Computer Science @ NPRU** — Studying systems programming, tooling architecture, and applied software engineering.
- **Gaming & Live Streaming** — Performance overlays, frame pacing inspection, and stream-ready workflows.
- **Video Editing & AI Workflows** — RIFE frame interpolation, motion blur pipelines, and ONNX Runtime acceleration.

## Featured Project — X1T Hub

<a href="https://github.com/x1Swimz/x1t-hub">
  <img src="./assets/x1t-hub-showcase.svg" alt="X1T Hub v1.8.5 Flagship Project Showcase" width="100%" />
</a>

[**X1T Hub**](https://github.com/x1Swimz/x1t-hub) (`v1.8.5`, MIT) is a local-first Windows x64 desktop suite built with **Tauri 2**, a **7-crate Rust workspace**, **Next.js 14** static export, and **ONNX Runtime** (`DirectML` / `TensorRT` / `CUDA` / `OpenVINO`).

| Module | Crate / UI | What it does |
| --- | --- | --- |
| **Universal Downloader** | `x1t-ud` | Queues video, audio, and photo downloads across 15 sites. |
| **TikTok Checker** | `x1t-checker` | Inspects and downloads TikTok media with FPS comparison. |
| **FPS Patcher Studio** | `x1t-fps` | Probes, repairs, and batch-patches frame timing and container metadata with watch-folder auto-patch and undo history. |
| **X1T Overlay** | `OverlayTab` | Performance overlay powered by PresentMon with switchable profiles. |
| **Motion Blur** | `x1t-blur` | RIFE frame-interpolation motion blur pipeline with scene-cut detection and shutter-weight accumulation. |
| **Smooth Frame** | `x1t-smooth` | 3-stage `Decode -> Infer -> Encode` frame interpolation pipeline with scene-cut detection. |

Shared infrastructure lives in `x1t-core` (shared types and Windows Job Objects) and `x1t-cli` (CLI dispatcher).

## Tech Stack & Workflow

<img src="./assets/stack.svg" alt="Tech Stack and Workflow" width="100%" />

## Connect

All links in one place: **[yurabio.com/Dataria](https://yurabio.com/Dataria)**

<img src="./assets/footer.svg" alt="dataria Profile Footer" width="100%" />
