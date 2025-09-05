import csv
import re
import subprocess
import features as F
import params as P


def filter_output(source_file_path, regex, callback, debug=False):
  cmd = [P.FEATURE_EXTRACTOR_PATH, source_file_path, "--", "-fopenmp"]
  output = subprocess.run(cmd, capture_output=True, text=True)
  pattern = re.compile(regex)

  for line in output.stdout.split('\n'):
    match = pattern.match(line)

    if match:
      if debug:
        print(">> " + line)
      callback(match)
    elif debug:
      print("   " + line)


def write_csv(all_features, output_path):
  keys = ["benchmark"] + F.Features.get_features_keys()

  with open(output_path, 'w', newline='') as output_file:
    dict_writer = csv.DictWriter(output_file, keys)
    dict_writer.writeheader()
    dict_writer.writerows(all_features)


def make_benchmark(cwd, bm, c):
  cmd = ["make", bm, f"CLASS={c}"]
  subprocess.run(cmd, cwd=cwd)


def clean_benchmarks(cwd):
  cmd = ["make", "clean"]
  subprocess.run(cmd, cwd=cwd)
