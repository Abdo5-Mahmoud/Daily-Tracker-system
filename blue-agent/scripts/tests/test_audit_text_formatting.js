const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { auditFile } = require('../audit_text_formatting');

const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'fmt-audit-'));

try {
  const cleanFile = path.join(tmpDir, 'clean.md');
  fs.writeFileSync(
    cleanFile,
    [
      '# عنوان عربي صافي',
      'Pure English heading',
      '',
      '```ts',
      '// تعليق عربي جوه كود block مسموح',
      'const x = 1;',
      '```',
      '',
      'سطر عربي كامل بدون حروف لاتينية',
    ].join('\n'),
    'utf-8'
  );
  assert.equal(auditFile(cleanFile).length, 0, 'Expected clean file to have 0 violations');

  const dirtyFile = path.join(tmpDir, 'dirty.md');
  fs.writeFileSync(
    dirtyFile,
    [
      'سطر سليم مية في المية',
      'سطر فيه كلمة English غلط هنا',
      'Clean English line',
    ].join('\n'),
    'utf-8'
  );
  const violations = auditFile(dirtyFile);
  assert.equal(violations.length, 1, 'Expected 1 mixed-language violation');
  assert.equal(violations[0].lineNumber, 2);

  console.log('PASS: test_audit_text_formatting');
} finally {
  fs.rmSync(tmpDir, { recursive: true, force: true });
}
