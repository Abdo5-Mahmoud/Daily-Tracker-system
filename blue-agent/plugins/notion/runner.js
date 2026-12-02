#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');

// Locate root .env file (blue-agent/plugins/notion -> root)
const envPath = path.resolve(__dirname, '..', '..', '..', '.env');

if (fs.existsSync(envPath)) {
  const content = fs.readFileSync(envPath, 'utf8');
  for (const line of content.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#')) continue;
    const eqIdx = trimmed.indexOf('=');
    if (eqIdx !== -1) {
      const key = trimmed.slice(0, eqIdx).trim();
      const val = trimmed.slice(eqIdx + 1).trim();
      if (!process.env[key] && val) {
        process.env[key] = val;
      }
    }
  }
}

if (!process.env.NOTION_TOKEN) {
  process.stderr.write('[notion-mcp] WARNING: NOTION_TOKEN is not set in .env!\n');
}

const isWin = process.platform === 'win32';
const cmd = isWin ? (process.env.ComSpec || 'cmd.exe') : 'npx';
const args = isWin
  ? ['/d', '/s', '/c', 'npx -y @notionhq/notion-mcp-server']
  : ['-y', '@notionhq/notion-mcp-server'];

const child = spawn(cmd, args, {
  stdio: 'inherit',
  shell: false,
  env: process.env
});

child.on('exit', (code) => {
  process.exit(code || 0);
});

child.on('error', (err) => {
  process.stderr.write(`[notion-mcp] Failed to spawn server: ${err.message}\n`);
  process.exit(1);
});
