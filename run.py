import argparse
import json
import logging
import os
import time

import numpy as np
import pandas as pd
import yaml


# ------------------------------------
# Setup Logger
# ------------------------------------

def setup_logger(log_file):

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True
    )


# ------------------------------------
# Write Metrics JSON
# ------------------------------------

def write_metrics(output_path, metrics):

    with open(output_path, "w") as file:
        json.dump(metrics, file, indent=4)


# ------------------------------------
# Load and Validate Config File
# ------------------------------------

def load_config(config_path):

    if not os.path.exists(config_path):
        raise FileNotFoundError(
            f"Config file not found : {config_path}"
        )

    with open(config_path, "r") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError(
            "Invalid config structure."
        )

    required_fields = [
        "seed",
        "window",
        "version"
    ]

    for field in required_fields:

        if field not in config:
            raise ValueError(
                f"Missing config field : {field}"
            )

    return config


# ------------------------------------
# Load and Validate Dataset
# ------------------------------------

def load_dataset(csv_path):

    if not os.path.exists(csv_path):
        raise FileNotFoundError(
            f"Input file not found : {csv_path}"
        )

    if os.path.getsize(csv_path) == 0:
        raise ValueError(
            "CSV file is empty."
        )

    try:
        data = pd.read_csv(csv_path)

    except Exception:
        raise ValueError(
            "Invalid CSV format."
        )

    if data.empty:
        raise ValueError(
            "Dataset is empty."
        )

    if "close" not in data.columns:
        raise ValueError(
            "'close' column is missing."
        )

    return data


# ------------------------------------
# Generate Rolling Mean and Signals
# ------------------------------------

def generate_signal(data, window):

    # First (window-1) rows become NaN
    data["rolling_mean"] = (
        data["close"]
        .rolling(window=window)
        .mean()
    )

    # signal = 1 if close > rolling_mean
    # otherwise 0

    data["signal"] = np.where(

        (data["rolling_mean"].notna())
        &
        (data["close"] >
         data["rolling_mean"]),

        1,
        0
    )

    return data


# ------------------------------------
# Main Function
# ------------------------------------

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input",
        required=True,
        help="Path of data.csv"
    )

    parser.add_argument(
        "--config",
        required=True,
        help="Path of config.yaml"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Path of metrics.json"
    )

    parser.add_argument(
        "--log-file",
        required=True,
        help="Path of run.log"
    )

    args = parser.parse_args()

    setup_logger(args.log_file)

    start_time = time.time()

    logging.info("Job Started.")

    version = "unknown"

    try:

        # --------------------------
        # Load Config File
        # --------------------------

        config = load_config(
            args.config
        )

        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)

        logging.info(
            f"Config Validated "
            f"(seed={seed}, "
            f"window={window}, "
            f"version={version})"
        )

        # --------------------------
        # Load Dataset
        # --------------------------

        data = load_dataset(
            args.input
        )

        logging.info(
            f"Rows Loaded : {len(data)}"
        )

        # --------------------------
        # Processing
        # --------------------------

        logging.info(
            "Computing Rolling Mean."
        )

        data = generate_signal(
            data,
            window
        )

        logging.info(
            "Signal Generation Completed."
        )

        # --------------------------
        # Metrics
        # --------------------------

        latency_ms = int(

            (time.time() - start_time)
            * 1000

        )

        signal_rate = float(

            data["signal"].mean()

        )

        metrics = {

            "version":
            version,

            "rows_processed":
            int(len(data)),

            "metric":
            "signal_rate",

            "value":
            round(signal_rate, 4),

            "latency_ms":
            latency_ms,

            "seed":
            seed,

            "status":
            "success"
        }

        write_metrics(
            args.output,
            metrics
        )

        logging.info(
            f"Metrics Generated : {metrics}"
        )

        logging.info(
            "Job Completed Successfully."
        )

        # Print metrics on terminal

        print(

            json.dumps(
                metrics,
                indent=4
            )

        )

    except Exception as error:

        # --------------------------
        # Error Metrics
        # --------------------------

        metrics = {

            "version":
            version,

            "status":
            "error",

            "error_message":
            str(error)
        }

        write_metrics(
            args.output,
            metrics
        )

        logging.exception(
            str(error)
        )

        print(

            json.dumps(
                metrics,
                indent=4
            )

        )

        # Docker will return
        # non-zero exit code

        raise


# ------------------------------------
# Execute Program
# ------------------------------------

if __name__ == "__main__":
    main()