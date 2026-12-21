// apps/worker/src/lib/benchtrack.ts
// Client for the BenchTrack 7 REST service on the shop server (BENCH_URL, over the site VPN).
// API key goes in X-Api-Key. JSON both ways. These four calls are all we use.
import { UnrecoverableError } from 'bullmq';

const BASE = process.env.BENCH_URL!;
const TIMEOUT_MS = 10_000;

export type Stage = 'WAX' | 'INVEST' | 'CAST' | 'WEIGHED' | 'FINISH' | 'SHIPPED';

export interface NewJob {
  ext_ref: string; // our order number, e.g. CC-10482
  cust_code: string; // BenchTrack customer code, e.g. HALE02
  alloy: string;
  qty: number;
  est_weight_g: number;
  due_date: string; // YYYY-MM-DD
  model_url: string; // BenchTrack downloads the model from here while it creates the job,
  //                    and only answers once it has its own copy
}

export interface JobChange {
  job_no: string; // e.g. 26-3317
  stage: Stage;
  cast_weight_g?: number; // set from WEIGHED on
  tracking_no?: string; // set on SHIPPED
  changed_at: string;
}

async function call(method: string, path: string, body?: unknown) {
  // A timeout or refused connection throws here and the queue tries again.
  const res = await fetch(BASE + path, {
    method,
    headers: { 'X-Api-Key': process.env.BENCH_KEY!, 'Content-Type': 'application/json' },
    body: body ? JSON.stringify(body) : undefined,
    signal: AbortSignal.timeout(TIMEOUT_MS),
  });
  if (res.status >= 500) throw new Error(`BenchTrack ${res.status} on ${method} ${path}`);
  if (res.status >= 400) {
    // Our data is wrong (unknown alloy, dead customer code). Trying again won't help.
    throw new UnrecoverableError(`BenchTrack ${res.status}: ${await res.text()}`);
  }
  return res.status === 204 ? null : res.json();
}

// GET /v7/jobs?ext_ref=CC-10482  ->  200 { jobs: [{ job_no, stage }] }, empty list if none
export async function findJobByRef(extRef: string): Promise<string | null> {
  const { jobs } = await call('GET', `/v7/jobs?ext_ref=${encodeURIComponent(extRef)}`);
  return jobs[0]?.job_no ?? null;
}

// POST /v7/jobs  ->  201 { job_no }
export async function createJob(job: NewJob): Promise<string> {
  const { job_no } = await call('POST', '/v7/jobs', job);
  return job_no;
}

// GET /v7/jobs/changes?cursor=...  ->  200 { changes: JobChange[], next_cursor }
export async function getChanges(
  cursor: string,
): Promise<{ changes: JobChange[]; next_cursor: string }> {
  return call('GET', `/v7/jobs/changes?cursor=${encodeURIComponent(cursor)}`);
}

// POST /v7/jobs/{job_no}/release  { paid_ref }  ->  204
// Takes the payment hold off so shipping can print a label. Releasing twice is fine.
export async function releaseJob(jobNo: string, body: { paid_ref: string }): Promise<void> {
  await call('POST', `/v7/jobs/${jobNo}/release`, body);
}
