import argparse
import json
import os

from processor import baseline_process, optimized_process
from utils import time_it


@time_it
def run_baseline(folder):

    return baseline_process(folder)


@time_it
def run_optimized(folder):

    return optimized_process(folder)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("--mode", required=True)

    parser.add_argument("--input", default="bulk_data")

    parser.add_argument("--output", default="output")

    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    if args.mode == "baseline":

        files, baseline_time = run_baseline(args.input)

        result = {
            "filesProcessed": files,
            "baselineSeconds": baseline_time,
            "optimizedSeconds": None,
            "speedupX": None,
            "methodUsed": "none"
        }


    elif args.mode == "optimized":

        files, optimized_time = run_optimized(args.input)

        files2, baseline_time = run_baseline(args.input)

        speedup = baseline_time / optimized_time

        result = {
            "filesProcessed": files,
            "baselineSeconds": baseline_time,
            "optimizedSeconds": optimized_time,
            "speedupX": round(speedup, 2),
            "methodUsed": "multiprocessing"
        }


    with open(f"{args.output}/performance_results.json", "w") as f:

        json.dump(result, f, indent=4)


    print("Results saved")


if __name__ == "__main__":
    main()