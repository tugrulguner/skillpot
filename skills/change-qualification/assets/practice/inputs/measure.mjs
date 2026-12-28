import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const digest = bytes => createHash('sha256').update(bytes).digest('hex');
const mode = process.argv[2];
const pairs = process.argv.slice(3).map(path => {
  const load = () => readFileSync('dist/' + path, path.endsWith('.html') ? 'utf8' : null);
  return [load(), load()];
});
function sweep() {
  for (const [a,b] of pairs) {
    const ok = mode === 'base' ? digest(a) === digest(b) :
      typeof a === 'string' ? a === b : a.equals(b);
    if (!ok) throw Error('input mismatch');
  }
}
for(let i=0;i<10;i++) sweep();
const start = process.hrtime.bigint();
for(let i=0;i<100;i++) sweep();
console.log(String(process.hrtime.bigint() - start));
