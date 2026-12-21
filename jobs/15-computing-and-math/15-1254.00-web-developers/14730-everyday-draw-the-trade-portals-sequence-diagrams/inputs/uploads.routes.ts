// apps/api/src/routes/uploads.ts
// Upload a model, get a quote. The price itself is worked out in the worker (check-file).
import { randomUUID } from 'node:crypto';
import path from 'node:path';
import { Router } from 'express';
import { S3Client, PutObjectCommand, HeadObjectCommand } from '@aws-sdk/client-s3';
import { getSignedUrl } from '@aws-sdk/s3-request-presigner';
import { db } from '../lib/db';
import { queue } from '../lib/queue';
import { requireCustomer } from '../middleware/session';

const s3 = new S3Client({ region: 'us-east-1' });
const BUCKET = process.env.MODELS_BUCKET!;
const MAX_BYTES = 80 * 1024 * 1024;
const EXTENSIONS = ['.stl', '.3dm'];
const ALLOYS = ['SS925', '10KY', '14KY', '14KW', '14KR', '18KY', 'BRZ'];

export const uploadsRouter = Router();

// POST /api/files
uploadsRouter.post('/files', requireCustomer, async (req, res) => {
  const { name, bytes, alloy, qty } = req.body;
  const ext = path.extname(name ?? '').toLowerCase();

  if (!EXTENSIONS.includes(ext)) return res.status(422).json({ error: 'file_type' });
  if (bytes > MAX_BYTES) return res.status(422).json({ error: 'file_too_big' });
  if (!ALLOYS.includes(alloy) || !(qty >= 1 && qty <= 500)) {
    return res.status(422).json({ error: 'bad_options' });
  }

  const fileId = randomUUID();
  const key = `models/${req.customer.id}/${fileId}${ext}`;
  await db.query(
    `insert into files (id, customer_id, s3_key, original_name, alloy, qty)
     values ($1, $2, $3, $4, $5, $6)`,
    [fileId, req.customer.id, key, name, alloy, qty],
  );

  // Signed here with our own credentials, S3 isn't contacted until the browser does the PUT.
  const uploadUrl = await getSignedUrl(
    s3,
    new PutObjectCommand({ Bucket: BUCKET, Key: key }),
    { expiresIn: 15 * 60 },
  );
  res.status(201).json({ fileId, uploadUrl });
});

// POST /api/files/:id/complete   (browser calls this once its PUT to S3 has finished)
uploadsRouter.post('/files/:id/complete', requireCustomer, async (req, res) => {
  const file = await db.oneOrNone(
    `select * from files where id = $1 and customer_id = $2`,
    [req.params.id, req.customer.id],
  );
  if (!file) return res.sendStatus(404);

  try {
    await s3.send(new HeadObjectCommand({ Bucket: BUCKET, Key: file.s3_key }));
  } catch (err: any) {
    if (err.name === 'NotFound') return res.status(409).json({ error: 'not_uploaded' });
    throw err;
  }

  const quoteId = await startQuote(file.id, req.customer.id);
  res.status(202).json({ quoteId });
});

// GET /api/quotes/:id   (polled by the browser while status is 'checking')
uploadsRouter.get('/quotes/:id', requireCustomer, async (req, res) => {
  const q = await db.oneOrNone(
    `select id, status, est_weight_g, total_cents, expires_at
       from quotes where id = $1 and customer_id = $2`,
    [req.params.id, req.customer.id],
  );
  if (!q) return res.sendStatus(404);
  res.json(q);
});

// POST /api/quotes/:id/reprice   (quote ran out: same file, fresh quote at today's metal)
uploadsRouter.post('/quotes/:id/reprice', requireCustomer, async (req, res) => {
  const old = await db.oneOrNone(
    `select file_id from quotes where id = $1 and customer_id = $2`,
    [req.params.id, req.customer.id],
  );
  if (!old) return res.sendStatus(404);
  const quoteId = await startQuote(old.file_id, req.customer.id);
  res.status(202).json({ quoteId });
});

async function startQuote(fileId: string, customerId: number): Promise<string> {
  const quoteId = randomUUID();
  await db.query(
    `insert into quotes (id, file_id, customer_id, status) values ($1, $2, $3, 'checking')`,
    [quoteId, fileId, customerId],
  );
  await queue.add('check-file', { quoteId }, {
    attempts: 3,
    backoff: { type: 'fixed', delay: 10_000 },
  });
  return quoteId;
}
