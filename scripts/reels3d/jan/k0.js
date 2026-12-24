// kit 3D em Node: avatares + ambientes + exportador para ./toon
const fs = require('fs'), path = require('path'), cp = require('child_process'); const { createCanvas, GlobalFonts, loadImage, Path2D } = require('@napi-rs/canvas');
const THREE = require('three'); for (const w of [500, 600, 700, 800, 900]) GlobalFonts.registerFromPath(__dirname + `/fonts/M${w}.ttf`, 'M' + w);
const document = { createElement: () => createCanvas(8, 8) };
const eo = k => 1 - Math.pow(1 - k, 3), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)); function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
