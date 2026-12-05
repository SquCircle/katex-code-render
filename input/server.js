#!/usr/bin/env node
/**
 * pickCat 个人主页头图上传器 —— 本地服务器
 *
 *   node server.js            # 默认 http://localhost:8787
 *   PORT=9000 node server.js
 *   UPSTREAM=https://pickcat.dao3.fun node server.js
 *
 * 为什么需要这个服务器：
 *   1) 后端会校验 Origin，浏览器从 localhost 直连会被 403（CORS/CSRF 拦截）
 *   2) 会话 Cookie 是 HttpOnly + Secure，必须同源代理才能带上
 * 所以本服务器把 /api/* 反向代理到上游，页面本身与 API 同源。
 *
 * 零依赖，只用 Node 内置模块（Node >= 18）。
 */
const http = require('http');
const https = require('https');
const zlib = require('zlib');
const fs = require('fs');
const path = require('path');
const { URL } = require('url');

const PORT = Number(process.env.PORT || 8787);
const HOST = process.env.HOST || '127.0.0.1';
const UPSTREAM = process.env.UPSTREAM || 'https://pickcat.dao3.fun';
const PUBDIR = path.join(__dirname, 'public');

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.webp': 'image/webp',
  '.ico': 'image/x-icon',
};

function serveStatic(req, res, pathname) {
  let rel = decodeURIComponent(pathname);
  if (rel === '/' || rel === '') rel = '/index.html';
  const file = path.join(PUBDIR, path.normalize(rel).replace(/^([/\\])+/, ''));
  if (!file.startsWith(PUBDIR)) {
    res.writeHead(403).end('forbidden');
    return;
  }
  fs.readFile(file, (err, buf) => {
    if (err) {
      res.writeHead(404, { 'content-type': 'text/plain; charset=utf-8' }).end('404 not found');
      return;
    }
    res.writeHead(200, {
      'content-type': MIME[path.extname(file).toLowerCase()] || 'application/octet-stream',
      'cache-control': 'no-store',
    });
    res.end(buf);
  });
}

/** 读取请求体（图片最大 ~20MiB，直接缓冲即可） */
function readBody(req) {
  return new Promise((resolve, reject) => {
    const chunks = [];
    let size = 0;
    req.on('data', (c) => {
      size += c.length;
      if (size > 32 * 1024 * 1024) {
        reject(new Error('request body too large'));
        req.destroy();
        return;
      }
      chunks.push(c);
    });
    req.on('end', () => resolve(Buffer.concat(chunks)));
    req.on('error', reject);
  });
}

/** 改写上游 Set-Cookie：去掉 Domain / Secure，本地 http 才能存下并发送 */
function rewriteCookies(setCookie) {
  if (!setCookie) return [];
  const list = Array.isArray(setCookie) ? setCookie : [setCookie];
  return list.map((c) =>
    c
      .split(';')
      .filter((p) => {
        const k = p.trim().toLowerCase();
        return !k.startsWith('domain=') && k !== 'secure';
      })
      .join(';')
  );
}

async function proxy(req, res) {
  const body = ['GET', 'HEAD'].includes(req.method) ? null : await readBody(req);
  const target = new URL(req.url, UPSTREAM);

  // 关键：剥掉浏览器带来的 Origin / Referer，否则上游按跨域拒绝（403）
  const headers = { ...req.headers };
  delete headers.origin;
  delete headers.referer;
  delete headers.host;
  delete headers['content-length'];
  delete headers['transfer-encoding'];
  headers.host = target.host;
  headers['accept-encoding'] = 'identity'; // 关键：拿未压缩响应，避免二次解压问题
  if (body) headers['content-length'] = String(body.length);

  const upstreamRes = await new Promise((resolve, reject) => {
    const r = https.request(
      {
        protocol: target.protocol,
        hostname: target.hostname,
        port: target.port || 443,
        path: target.pathname + target.search,
        method: req.method,
        headers,
      },
      resolve
    );
    r.on('error', reject);
    if (body) r.write(body);
    r.end();
  });

  const out = { ...upstreamRes.headers };
  delete out['content-length'];
  delete out['transfer-encoding'];
  const sc = rewriteCookies(upstreamRes.headers['set-cookie']);
  if (sc.length) out['set-cookie'] = sc;
  out['cache-control'] = 'no-store';

  const chunks = [];
  await new Promise((resolve, reject) => {
    upstreamRes.on('data', (c) => chunks.push(c));
    upstreamRes.on('end', resolve);
    upstreamRes.on('error', reject);
  });
  let buf = Buffer.concat(chunks);
  // 上游（nginx）经常无视 accept-encoding: identity 仍然 gzip，这里统一解压
  const enc = String(upstreamRes.headers['content-encoding'] || '').toLowerCase();
  if (enc.includes('br') || enc.includes('brotli')) buf = zlib.brotliDecompressSync(buf);
  else if (enc.includes('gzip')) buf = zlib.gunzipSync(buf);
  else if (enc.includes('deflate')) buf = zlib.inflateSync(buf);
  delete out['content-encoding'];

  res.writeHead(upstreamRes.statusCode || 502, out);
  res.end(buf);
}

const server = http.createServer(async (req, res) => {
  try {
    const { pathname } = new URL(req.url, `http://${req.headers.host || 'localhost'}`);
    // /api/* 走接口；/images/* 是默认头图、头像等静态资源，也一起代理保证同源
    if (pathname.startsWith('/api/') || pathname.startsWith('/images/')) {
      await proxy(req, res);
      return;
    }
    if (pathname === '/__info') {
      res.writeHead(200, { 'content-type': 'application/json; charset=utf-8' });
      res.end(JSON.stringify({ upstream: UPSTREAM, port: PORT }));
      return;
    }
    serveStatic(req, res, pathname);
  } catch (err) {
    res.writeHead(502, { 'content-type': 'application/json; charset=utf-8' });
    res.end(JSON.stringify({ error: 'proxy_failed', detail: String(err && err.message) }));
  }
});

server.listen(PORT, HOST, () => {
  console.log(`\n  pickCat 主页头图上传器`);
  console.log(`  本地地址 : http://localhost:${PORT}`);
  console.log(`  上游 API : ${UPSTREAM}/api/v1`);
  console.log(`  停止     : Ctrl+C\n`);
});
