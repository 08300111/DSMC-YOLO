# DSMC-YOLO inference demo

This release contains 60 distinct checkpoints and five selected PCB training tiles, one per class (SC, RM, WS, CR, EC). These examples demonstrate that the detectors run. They cannot reproduce the reported benchmark metrics or production-line false alarm rates. The complete validation and industrial evaluation datasets are excluded.

## Download

Open **Releases** and download these four files to one folder. Use the release assets, not GitHub's automatically generated source archives.

- DSMC-YOLO-demo.zip.001
- DSMC-YOLO-demo.zip.002
- DSMC-YOLO-demo.zip.003
- join_demo.py

Run the following in that folder with Python 3.9 or later. The script verifies each part, joins the three parts and checks the final ZIP against the original SHA-256.

~~~text
python join_demo.py
~~~

Extract DSMC-YOLO-demo.zip and open the DSMC-YOLO-demo folder. Use a short extraction path on Windows. SHA256SUMS.txt contains the checksums for manual verification.

## Run on Windows

In a fresh 64-bit Python 3.12 environment, run the following commands from the extracted folder.

~~~text
python -m pip install -r requirements-windows.txt
python ultralytics-26.2.6/00-local/run.py
~~~

The default command prints predicted classes and confidence scores for DSMC-YOLO. Append all to run the 60 checkpoints on the five tiles. A successful run covers 300 model-image pairs. It does not mean that every model detected every defect.

## Run on Linux

Use x86-64 Linux, GNU tar and Python 3.9 or later. Allow at least 10 GiB of additional free space for the bundled environment.

~~~text
python3 ultralytics-26.2.6/00-local/run.py verify
python3 ultralytics-26.2.6/00-local/run.py
~~~

Windows CPU inference has been tested. The Linux environment archives passed integrity checks but have not been tested independently.
