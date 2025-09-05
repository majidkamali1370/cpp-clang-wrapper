import re
import util

class Features:
  def __init__(self, source_file_name):
    self.source_file = source_file_name
    self.features = dict()

  def get_features_keys():
    return ["feature_num_loops", "feature_parallel_constructs_omp",
            "feature_mem_stores", "feature_mem_loads", "feature_max_loop_nest",
            "feature_num_int_ops", "feature_num_float_ops",
            "feature_num_branches", "feature_total_lines_count"]

  def get_features(self):
    def handle_match(match: re.Match):
      self.features[match.group(1)] = int(match.group(2))

    util.filter_output(self.source_file, r"\b(feature_\w+)\s:\s(\d+)", handle_match)
    return self.features
