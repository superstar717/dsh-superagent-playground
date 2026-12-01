#!/usr/bin/env node
// 视频号单条提取管线：TikHub 详情已取 → 下载(https+Referer) → md5 校验 → 本地解密服务解密 → ftyp 校验
// 解密服务复用 ~/姜胡说/jiamu-wechat-channels-downloader-skill 的 decrypt-runtime（身份校验 + WASM）
import { execFileSync } from 'node:child_process';
import { existsSync, openSync, readSync, closeSync, readFileSync, statSync } from 'node:fs';

const ID = process.argv[2] || 'ALyVUIZkhw';
const EXP = `${process.env.HOME}/.local/share/wechat-sph/exports/${ID}`;
const { startDecryptService } = await import('/Users/huweixing/%E5%A7%9C%E8%83%A1%E8%AF%B4/jiamu-wechat-channels-downloader-skill/scripts/decrypt-runtime.mjs');

const detail = JSON.parse(readFileSync(`${EXP}/tikhub_detail.json`, 'utf8')).data;
const m = detail.media;
const videoUrl = m.full_url.replace(/^http:\/\//, 'https://') + (m.url_token || '');
const enc = `${EXP}/media/${ID}_enc.mp4`;

console.log(`[${ID}] 下载 ${(m.file_size / 1024 / 1024).toFixed(1)}MB …`);
execFileSync('curl', ['-s', '--fail', '-L', videoUrl,
  '-H', 'Referer: https://channels.weixin.qq.com/',
  '-o', enc, '--max-time', '1800'], { stdio: 'inherit' });
const size = statSync(enc).size;
console.log(`[${ID}] 下载完成 ${(size / 1024 / 1024).toFixed(1)}MB，md5 校验…`);
const md5 = execFileSync('md5', ['-q', enc]).toString().trim();
console.log(`[${ID}] md5 期望=${m.md5} 实际=${md5} ${md5 === m.md5 ? 'MATCH' : 'MISMATCH(继续，以解密ftyp为准)'}`);

const session = await startDecryptService({ autoInstall: false });
const dec = `${EXP}/media/${ID}_dec.mp4`;
try {
  execFileSync('curl', ['-s', '--fail', session.apiUrl, '-X', 'POST',
    '-F', `video=@${enc}`, '-F', `decode_key=${m.decode_key}`,
    '-o', dec, '-w', 'HTTP:%{http_code}', '--max-time', '3600'], { stdio: 'inherit' });
} finally { session.stop(); }
if (!existsSync(dec)) throw new Error('解密输出不存在');
const fd = openSync(dec, 'r'); const header = Buffer.alloc(8); readSync(fd, header, 0, 8, 0); closeSync(fd);
if (header.toString('utf8', 4, 8) !== 'ftyp') throw new Error(`解密后 ftyp 不匹配: "${header.toString('utf8', 4, 8)}"`);
console.log(`[${ID}] 解密完成 → ${dec}`);
