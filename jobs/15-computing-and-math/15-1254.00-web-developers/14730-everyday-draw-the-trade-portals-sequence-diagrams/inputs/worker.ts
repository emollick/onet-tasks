// apps/worker/src/index.ts
// One process, one BullMQ queue ('portal'). Runs on the same VPS as the API.
// Every BenchTrack call the portal makes starts in this process.
import { Worker, Job, UnrecoverableError } from 'bullmq';
import { GetObjectCommand, S3Client } from '@aws-sdk/client-s3';
import { getSignedUrl } from '@aws-sdk/s3-request-presigner';
import { db } from './lib/db';
import { queue, connection } from './lib/queue';
import { sendEmail } from './lib/email';
import { getSpot } from './lib/spotFeed';
import { measureModel, meshProblems } from './lib/mesh';
import { priceQuote } from './lib/pricing';
import { addBusinessDays } from './lib/dates';
import { sendSignInLink } from './jobs/sendLink';
import { syncJobs } from './jobs/syncJobs';
import * as bench from './lib/benchtrack';

const DESK = 'desk@claverickcasting.com';
const HOLD_HOURS = 4;
const s3 = new S3Client({ region: 'us-east-1' });
const BUCKET = process.env.MODELS_BUCKET!;

// ---------- check-file ----------

async function checkFile(quoteId: string) {
  const q = await db.one(
    `select q.id, f.s3_key, f.original_name, f.alloy, f.qty, c.email, c.company
       from quotes q join files f on f.id = q.file_id join customers c on c.id = q.customer_id
      where q.id = $1`,
    [quoteId],
  );

  const obj = await s3.send(new GetObjectCommand({ Bucket: BUCKET, Key: q.s3_key }));
  const model = await measureModel(await obj.Body!.transformToByteArray(), q.s3_key);

  // holes in the mesh, walls too thin for the alloy, bigger than a flask
  const problems = meshProblems(model, q.alloy);
  if (problems.length > 0) return sendToDesk(quoteId, problems);

  let spot;
  try {
    spot = await getSpot(); // GET to the spot feed, 4 s timeout
    await db.query(`insert into metal_prices (xau, xag, fetched_at) values ($1, $2, now())`, [
      spot.xau,
      spot.xag,
    ]);
  } catch {
    // feed down: last price we stored is good enough
    spot = await db.one(`select xau, xag from metal_prices order by fetched_at desc limit 1`);
  }

  const price = priceQuote(model, q.alloy, q.qty, spot);
  await db.query(
    `update quotes
        set status = 'ready', est_weight_g = $2, price_per_g_cents = $3, labor_cents = $4,
            total_cents = $5, lead_days = $6, expires_at = now() + $7 * interval '1 hour'
      where id = $1`,
    [quoteId, price.weightG, price.perGramCents, price.laborCents, price.totalCents,
      price.leadDays, HOLD_HOURS],
  );
  await sendEmail('quote-ready', q.email, { quoteId, totalCents: price.totalCents });
}

async function sendToDesk(quoteId: string, problems: string[]) {
  await db.query(`update quotes set status = 'needs_review', problems = $2 where id = $1`, [
    quoteId,
    problems,
  ]);
  await sendEmail('quote-needs-review', DESK, { quoteId, problems });
}

// ---------- push-job ----------

async function pushJob(orderId: string) {
  const o = await db.one(
    `select o.*, q.est_weight_g, q.lead_days, f.s3_key, f.alloy, f.qty,
            c.email, c.bench_code
       from orders o join quotes q on q.id = o.quote_id join files f on f.id = q.file_id
       join customers c on c.id = o.customer_id
      where o.id = $1`,
    [orderId],
  );
  if (o.bench_job_no) return; // already over there

  // BenchTrack will happily create the same job twice, so look before posting. This is what
  // saves us when a POST timed out on our side but had gone through on theirs.
  let jobNo = await bench.findJobByRef(o.order_no);

  if (!jobNo) {
    const modelUrl = await getSignedUrl(
      s3,
      new GetObjectCommand({ Bucket: BUCKET, Key: o.s3_key }),
      { expiresIn: 24 * 3600 },
    );
    jobNo = await bench.createJob({
      ext_ref: o.order_no,
      cust_code: o.bench_code ?? 'WEB00', // WEB00 until the desk gives them a code
      alloy: o.alloy,
      qty: o.qty,
      est_weight_g: o.est_weight_g,
      due_date: addBusinessDays(new Date(), o.lead_days),
      model_url: modelUrl,
    });
  }

  await db.query(
    `update orders set status = 'in_production', bench_job_no = $2 where id = $1`,
    [orderId, jobNo],
  );
  await sendEmail('order-confirmed', o.email, { orderNo: o.order_no, jobNo });
}

// ---------- release-job ----------

async function releaseJob(orderId: string) {
  const o = await db.one(
    `select o.*, c.email from orders o join customers c on c.id = o.customer_id where o.id = $1`,
    [orderId],
  );
  await bench.releaseJob(o.bench_job_no, { paid_ref: o.balance_intent_id }); // ok to repeat
  await db.query(`update orders set status = 'released' where id = $1`, [orderId]);
  await sendEmail('receipt', o.email, { orderNo: o.order_no, totalCents: o.final_total_cents });
}

// ---------- wiring ----------

const worker = new Worker(
  'portal',
  async (job: Job) => {
    switch (job.name) {
      case 'send-link': return sendSignInLink(job.data.email, job.data.token);
      case 'check-file': return checkFile(job.data.quoteId);
      case 'push-job': return pushJob(job.data.orderId);
      case 'release-job': return releaseJob(job.data.orderId);
      case 'sync-jobs': return syncJobs();
    }
  },
  { connection, concurrency: 4 },
);

// Fires on every failed attempt. Only act when there won't be another one.
worker.on('failed', async (job, err) => {
  if (!job) return;
  const last = err instanceof UnrecoverableError || job.attemptsMade >= (job.opts.attempts ?? 1);
  if (!last) return;

  if (job.name === 'check-file') {
    await sendToDesk(job.data.quoteId, [`check crashed: ${err.message}`]);
  }
  if (job.name === 'push-job' || job.name === 'release-job') {
    await db.query(`update orders set status = 'needs_attention' where id = $1`, [job.data.orderId]);
    await sendEmail('bench-call-failed', DESK, {
      orderId: job.data.orderId,
      step: job.name,
      error: err.message,
    });
  }
  // sync-jobs: nothing to do, the next run picks up from the same cursor
});

await queue.upsertJobScheduler('sync-jobs', { every: 10 * 60 * 1000 }, { name: 'sync-jobs' });
