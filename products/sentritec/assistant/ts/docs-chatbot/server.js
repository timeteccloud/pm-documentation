import express from 'express';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const app = express();
const projectDir = dirname(fileURLToPath(import.meta.url));
const docsDir = resolve(projectDir, '../../../../docs');
const port = Number(process.env.PORT || 8000);

app.use(express.static(docsDir));

app.listen(port, () => {
  console.log(`Docs site available at http://localhost:${port}`);
});
