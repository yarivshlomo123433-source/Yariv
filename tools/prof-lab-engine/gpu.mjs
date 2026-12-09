// gpu.mjs: render Prof's Secret Lab scenes on this PC's NVIDIA GPU.
// No installs needed: uses the Chrome (or Edge) already on the PC, driven over CDP,
// and a tiny built-in web server (no python http.server step).
//
//   node gpu.mjs bench  <episode>                         time a few 4K frames, show which GPU is used
//   node gpu.mjs still  <episode> 0,2,5.5 [--w 540 --h 960] PNG stills -> <episode>/stills, prints probe()
//   node gpu.mjs render <episode> [--workers 2 --fps 60]   4K JPEG frames -> <episode>/frames (resumes)
//   node gpu.mjs encode <episode> [--fast]   frames (+ mix.wav) -> <episode>/out.mp4; default libx264 master, --fast = NVENC
//   node gpu.mjs all    <episode>                          render + encode
//
// <episode> is a folder name under episodes/ (e.g. secret6-ladder) or a path.

import { spawn, spawnSync } from 'node:child_process';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';

const ENGINE = path.dirname(fileURLToPath(import.meta.url));
const [cmd, epArg, ...rest] = process.argv.slice(2);
const opt = (name, def) => { const i = rest.indexOf('--' + name); return i >= 0 ? rest[i + 1] : def; };
const flag = (name) => rest.includes('--' + name);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

if (!cmd || !epArg) { console.log(fs.readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').slice(0, 11).join('\n')); process.exit(1); }
const EP = fs.existsSync(path.join(ENGINE, 'episodes', epArg)) ? path.join(ENGINE, 'episodes', epArg) : path.resolve(epArg);
if (!fs.existsSync(path.join(EP, 'scene.html'))) { console.error('No scene.html in', EP); process.exit(1); }

// ---------- static server: episode folder first, then engine folder (three.js, node_modules, fonts) ----------
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.ttf': 'font/ttf', '.png': 'image/png', '.jpg': 'image/jpeg', '.wav': 'audio/wav' };
function serve() {
  return new Promise((res) => {
    const s = http.createServer((req, rsp) => {
      const rel = decodeURIComponent(req.url.split('?')[0]).replace(/^\/+/, '');
      for (const root of [EP, ENGINE]) {
        const f = path.join(root, rel);
        if (f.startsWith(root) && fs.existsSync(f) && fs.statSync(f).isFile()) {
          rsp.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' });
          return fs.createReadStream(f).pipe(rsp);
        }
      }
      rsp.writeHead(404); rsp.end();
    });
    s.listen(0, '127.0.0.1', () => res(s));
  });
}

// ---------- browser over CDP, forced onto the high-performance (NVIDIA) GPU ----------
function findBrowser() {
  const c = [process.env.PROF_BROWSER,
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'];
  const b = c.find((p) => p && fs.existsSync(p));
  if (!b) throw new Error('Chrome/Edge not found; set PROF_BROWSER');
  return b;
}
let portSeq = 9400 + Math.floor(Math.random() * 400);
async function openPage(url, w = 540, h = 960) {
  const port = portSeq++;
  const prof = path.join(os.tmpdir(), 'prof-gpu-' + port);
  const br = spawn(findBrowser(), ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, '--no-first-run',
    `--window-size=${w},${h}`, '--use-angle=d3d11', '--ignore-gpu-blocklist', '--force_high_performance_gpu',
    '--disable-background-timer-throttling', '--disable-renderer-backgrounding', 'about:blank'], { stdio: 'ignore' });
  let tabs;
  for (let i = 0; i < 100 && !tabs; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); } catch { await sleep(150); } }
  const ws = new WebSocket(tabs.find((t) => t.type === 'page').webSocketDebuggerUrl);
  await new Promise((r) => (ws.onopen = r));
  let id = 0; const pend = {};
  ws.onmessage = (e) => {
    const m = JSON.parse(e.data);
    if (m.id && pend[m.id]) { pend[m.id](m); delete pend[m.id]; }
    else if (m.method === 'Runtime.exceptionThrown') console.log('PAGEERR', m.params.exceptionDetails.exception?.description?.split('\n')[0]);
    else if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') console.log('ERR', m.params.args.map((a) => a.value ?? a.description).join(' '));
  };
  const send = (method, params = {}) => new Promise((r) => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async (expression) => {
    const r = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
    if (r.result?.exceptionDetails) throw new Error(r.result.exceptionDetails.exception?.description || 'eval error');
    return r.result.result.value;
  };
  await send('Runtime.enable');
  await send('Page.navigate', { url });
  for (let i = 0; i < 600; i++) { await sleep(200); try { if (await ev('!!window.READY')) break; } catch {} if (i === 599) throw new Error('scene never set READY'); }
  const gpu = await ev(`(()=>{const g=document.createElement('canvas').getContext('webgl2');const d=g.getExtension('WEBGL_debug_renderer_info');return g.getParameter(d.UNMASKED_RENDERER_WEBGL)})()`);
  return { ev, gpu, close: () => { try { ws.close(); } catch {} br.kill(); } };
}
const grab = (t, type, q) => `(async()=>{await window.renderAt(${t});return document.querySelector('canvas').toDataURL('${type}',${q})})()`;
const warnGpu = (gpu) => console.log(/NVIDIA/i.test(gpu) ? 'GPU: ' + gpu : '!! NOT on NVIDIA: ' + gpu);

// ---------- ffmpeg (winget install may not be on PATH in old shells) ----------
function ffmpegExe() {
  if (spawnSync('ffmpeg', ['-version']).status === 0) return 'ffmpeg';
  const base = path.join(process.env.LOCALAPPDATA || '', 'Microsoft/WinGet/Packages');
  if (fs.existsSync(base)) for (const d of fs.readdirSync(base).filter((d) => d.startsWith('Gyan.FFmpeg'))) {
    const stack = [path.join(base, d)];
    while (stack.length) { const p = stack.pop(); for (const e of fs.readdirSync(p, { withFileTypes: true })) {
      const f = path.join(p, e.name); if (e.isDirectory()) stack.push(f); else if (e.name === 'ffmpeg.exe') return f; } }
  }
  throw new Error('ffmpeg not found');
}

// ---------- commands ----------
const W = 2160, H = 3840;
const server = await serve();
const base = `http://127.0.0.1:${server.address().port}/scene.html`;
try {
  if (cmd === 'bench') {
    const p = await openPage(`${base}?w=${W}&h=${H}`); warnGpu(p.gpu);
    const dur = await p.ev('window.DUR'); let tot = 0; const N = 15;
    for (let k = 0; k < N + 2; k++) { const t0 = performance.now(); await p.ev(grab((k / N) * dur, 'image/jpeg', 0.95)); if (k >= 2) tot += performance.now() - t0; }
    const ms = tot / N, frames = Math.round(dur * 60);
    console.log(`4K: ${ms.toFixed(0)} ms/frame per worker | ${frames} frames | ~${(frames * ms / 60000).toFixed(1)} min with 1 worker`);
    p.close();
  } else if (cmd === 'still') {
    const w = +opt('w', 540), h = +opt('h', 960); const times = (rest[0] && !rest[0].startsWith('--') ? rest[0] : '0').split(',').map(Number);
    const p = await openPage(`${base}?w=${w}&h=${h}${opt("q","")}`, w, h); warnGpu(p.gpu);
    fs.mkdirSync(path.join(EP, 'stills'), { recursive: true });
    for (const t of times) {
      await p.ev(`window.renderAt(${t})`);
      const d = await p.ev(grab(t, 'image/png', 1));
      const f = path.join(EP, 'stills', `t${t}.png`); fs.writeFileSync(f, Buffer.from(d.split(',')[1], 'base64'));
      let probe = ''; try { probe = JSON.stringify(await p.ev('window.probe ? window.probe() : null')); } catch {}
      console.log(t, f, probe);
    }
    p.close();
  }
  if (cmd === 'render' || cmd === 'all') {
    const n = +opt('workers', 2), FPS = +opt('fps', 60);
    const dir = path.join(EP, 'frames'); fs.mkdirSync(dir, { recursive: true });
    const t0 = Date.now(); let done = 0;
    await Promise.all([...Array(n).keys()].map(async (k) => {
      const p = await openPage(`${base}?w=${W}&h=${H}`); if (k === 0) warnGpu(p.gpu);
      const N = Math.round((await p.ev('window.DUR')) * FPS);
      for (let i = k; i < N; i += n) {
        const f = path.join(dir, `f${String(i).padStart(5, '0')}.jpg`); if (fs.existsSync(f)) continue;
        const d = await p.ev(grab(i / FPS, 'image/jpeg', 0.95));
        fs.writeFileSync(f, Buffer.from(d.split(',')[1], 'base64'));
        if (++done % 120 === 0) console.log(`${done} new frames of ${N}, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
      }
      p.close();
    }));
    console.log(`render done: ${done} new frames in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  }
  if (cmd === 'encode' || cmd === 'all') {
    const FPS = +opt('fps', 60); const out = path.join(EP, 'out.mp4'); const mix = path.join(EP, 'mix.wav');
    // Default = the README's master settings (libx264 slow crf 15). --fast = NVENC on the GPU for quick previews.
    const v = flag('fast') ? ['-c:v', 'h264_nvenc', '-preset', 'p5', '-cq', '18', '-b:v', '0'] : ['-c:v', 'libx264', '-preset', 'slow', '-crf', '15'];
    const args = ['-y', '-framerate', String(FPS), '-i', path.join(EP, 'frames', 'f%05d.jpg'), ...(fs.existsSync(mix) ? ['-i', mix, '-c:a', 'aac', '-b:a', '320k', '-shortest'] : []),
      '-vf', 'noise=alls=3:allf=t,format=yuv420p', ...v, out];
    const t0 = Date.now(); const r = spawnSync(ffmpegExe(), args, { stdio: 'inherit' });
    console.log(r.status === 0 ? `encode done: ${out} (${((Date.now() - t0) / 1000).toFixed(0)} s)` : 'encode FAILED');
  }
} finally { server.close(); }
