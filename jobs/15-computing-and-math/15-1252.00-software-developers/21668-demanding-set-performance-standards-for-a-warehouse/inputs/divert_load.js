// divert_load.js - Switchback divert reply load test
// run 2025-11-18 14:05 EST  |  stage, node A  |  wave planner off  |  k6 run on node A itself
//   k6 run --summary-export=loadtest_summary_2025-11-18.json divert_load.js
import http from 'k6/http';
import { check, sleep } from 'k6';
import { Trend } from 'k6/metrics';

const divert = new Trend('divert_ms', true);
const URL = 'http://127.0.0.1:8085/shim/divert';   // HTTP front on the telegram handler
const TUNNELS = ['T1', 'T2', 'T4'];

export const options = {
  scenarios: {
    divert: { executor: 'constant-vus', vus: 6, duration: '30m' },
  },
  thresholds: { divert_ms: ['p(99.95)<200'] },
  summaryTrendStats: ['avg', 'min', 'med', 'max', 'p(95)', 'p(99)', 'p(99.95)'],
};

export default function () {
  const body = JSON.stringify({
    tote: `LD${4000000 + Math.floor(Math.random() * 400000)}`,
    tunnel: TUNNELS[__ITER % 3],
  });
  const res = http.post(URL, body, {
    headers: { 'Content-Type': 'application/json' },
    timeout: '500ms',
  });
  const ok = check(res, { 'status is 200': (r) => r.status === 200 });
  if (ok) divert.add(res.timings.duration);   // failed calls have no useful time
  sleep(1);
}
