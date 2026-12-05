#!/usr/bin/env node
'use strict';

const fs = require('fs');
const path = require('path');
const vsctm = require('vscode-textmate');
const onig = require('vscode-oniguruma');

function fail(message) {
  console.error(message);
  process.exit(1);
}

// vscode-textmate returns UTF-16 code-unit indices; Python strings use code
// point indices.  Convert so non-BMP characters keep correct spans.
function codePointMap(text) {
  const map = new Array(text.length + 1).fill(0);
  let unit = 0;
  let point = 0;
  for (const ch of text) {
    const width = ch.length;
    for (let i = 0; i < width; i++) map[unit + i] = point;
    unit += width;
    point += 1;
  }
  map[text.length] = point;
  return map;
}

async function main() {
  const grammarPath = process.argv[2];
  const scopeName = process.argv[3];
  if (!grammarPath || !scopeName) {
    fail('usage: node tokenize.js <grammar.tmLanguage[.json]> <scopeName>');
  }

  const wasmPath = path.join(
    __dirname,
    'node_modules',
    'vscode-oniguruma',
    'release',
    'onig.wasm'
  );
  if (!fs.existsSync(wasmPath)) {
    fail(
      'vscode-oniguruma 未安装。请在 node 目录执行：npm install\n缺少：' +
        wasmPath
    );
  }

  await onig.loadWASM(fs.readFileSync(wasmPath));

  const registry = new vsctm.Registry({
    onigLib: Promise.resolve({
      createOnigScanner: (patterns) => new onig.OnigScanner(patterns),
      createOnigString: (s) => new onig.OnigString(s),
    }),
    loadGrammar: async (scope) => {
      if (scope !== scopeName) {
        // Optional sibling grammar lookup for simple external includes.
        const sibling = path.join(
          path.dirname(grammarPath),
          scope + '.tmLanguage.json'
        );
        if (fs.existsSync(sibling)) {
          return vsctm.parseRawGrammar(
            fs.readFileSync(sibling, 'utf8'),
            sibling
          );
        }
        return null;
      }
      return vsctm.parseRawGrammar(
        fs.readFileSync(grammarPath, 'utf8'),
        grammarPath
      );
    },
  });

  const grammar = await registry.loadGrammar(scopeName);
  if (!grammar) {
    fail('无法加载语法：' + scopeName);
  }

  let text = fs.readFileSync(0, 'utf8');
  text = text.replace(/\r\n/g, '\n').replace(/\r/g, '\n');
  const lines = text.split('\n');
  if (lines.length > 0 && lines[lines.length - 1] === '') lines.pop();
  if (lines.length === 0) lines.push('');

  let stack = vsctm.INITIAL_STATE;
  const result = [];
  for (const line of lines) {
    const tokenized = grammar.tokenizeLine(line, stack);
    stack = tokenized.ruleStack;
    const map = codePointMap(line);
    const tokens = [];
    for (const token of tokenized.tokens) {
      const startUnit = token.startIndex == null ? 0 : token.startIndex;
      let endUnit = token.endIndex == null ? line.length : token.endIndex;
      // vscode-textmate 会把行尾换行算进纯空白行的 token，裁掉。
      if (endUnit > line.length) endUnit = line.length;
      if (endUnit <= startUnit) continue;
      tokens.push({
        start: map[startUnit],
        end: map[endUnit],
        scopes: token.scopes,
      });
    }
    result.push(tokens);
  }

  process.stdout.write(JSON.stringify(result));
}

main().catch((error) => {
  const message = error && error.stack ? error.stack : String(error);
  console.error(message);
  if (String(message).includes("Cannot find module 'vscode-")) {
    console.error('请在 node 目录执行：npm install');
  }
  process.exit(1);
});
