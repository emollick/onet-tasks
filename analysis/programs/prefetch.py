# Copies the finished tasks' small records to the local disk ahead of the last version. Reads no result and prints only how many files were copied.
import sys, time
sys.path.insert(0, '/home/study/paper/analysis'); sys.argv = ['load.py']
import load
t = time.time()
for run in ('run2', 'run3'):
    print(run, 'copied', load.local(load.P / run / 's', load.LOCAL / run), f'{time.time() - t:.0f} s', flush=True)
