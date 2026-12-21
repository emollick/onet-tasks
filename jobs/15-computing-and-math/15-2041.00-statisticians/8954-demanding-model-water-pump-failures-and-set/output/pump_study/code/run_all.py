"""Rebuild the pump study from the data pulls.   python run_all.py --inputs ../../../inputs --output .."""
import argparse, os, tempfile, sys
sys.dont_write_bytecode = True
import step1_model_file, step2_fit, step3_interval, step4_forecast, step5_charts, step6_workbook

p = argparse.ArgumentParser(); p.add_argument("--inputs", required=True); p.add_argument("--output", required=True)
p.add_argument("--work", help="folder for intermediate files (default: a temporary folder)"); a = p.parse_args()
work = a.work or tempfile.mkdtemp(); os.makedirs(a.output, exist_ok=True)
step1_model_file.run(a.inputs, a.output, work); step2_fit.run(a.output, work); step3_interval.run(a.inputs, a.output, work)
step4_forecast.run(a.inputs, a.output, work); step5_charts.run(a.output, work); step6_workbook.run(a.output, work)
